#!/usr/bin/env python3
"""Runs the gen68331 BSP's test programs on mc683xx.

Each <test>.exe under the build's testsuites (not *.norun.exe) is
packed as a ROM image (objcopy -O binary: the vector table at offset
0) and run on gen68331.toml:

    mc683xx-run gen68331.toml --firmware <image> --bind console=stdio
        --seconds <budget>

with a per-test budget of board time.  Outcomes:

    PASS  the END banner, then a clean end: the BSP halts the CPU on
          shutdown, so mc683xx-run says reason=halted (exit status 3)
    FAIL  the run ended (halted, or a fault) without the END banner,
          or with an exit status other than 3
    HANG  the budget ran out (reason=budget, exit status 0)
    XFAIL a FAIL or HANG of a test whose state is EXPECTED_FAIL

The harness's own tests (HARNESS_TESTS) run the same way, with
standard input fed from a file and a pattern the console must match
for a PASS: rx/, SCI receive through the termios console, interrupt-
driven and polled (rx/Makefile; the polled one needs rx/build-polled,
configured from rx/config-polled.ini).

Usage: run-tests.py [--jobs N] [--seconds S] [--filter REGEX] [--out DIR]
These environment variables say where things are, each with a default
relative to this repo: RTEMS_TOOLCHAIN (the toolchain's prefix),
RTEMS_SOURCE, RTEMS_BUILD (the gen68331 build tree) and MC683XX_RUN
(the runner; by default the release build in ../mc683xx).
Writes DIR/<group>/<test>.out (console and runner lines) and
DIR/results.tsv, DIR/results.md.
"""

import argparse
import concurrent.futures
import os
import re
import subprocess
import sys
from pathlib import Path

HARNESS = Path(__file__).resolve().parent
ROOT = HARNESS.parent


def configured(variable, default):
    """The path the environment variable gives, or the default."""
    return Path(os.environ.get(variable) or default).resolve()


# paths.mk has the same variables and defaults for the Makefiles.
TOOLCHAIN = configured("RTEMS_TOOLCHAIN", ROOT / "toolchain")
SOURCE = configured("RTEMS_SOURCE", ROOT / "rtems")
BUILD = configured("RTEMS_BUILD", SOURCE / "build/m68k/gen68331")
OBJCOPY = TOOLCHAIN / "bin/m68k-rtems6-objcopy"
RUNNER = configured("MC683XX_RUN",
                    ROOT.parent / "mc683xx/target/release/mc683xx-run")
BOARD = HARNESS / "gen68331.toml"

# mc683xx-run exit statuses (crates/mc68331-run/src/main.rs).
EXIT_BUDGET = 0
EXIT_HALTED = 3

DEFAULT_SECONDS = 120.0
# Board-time budgets for tests that need more than the default.
SECONDS = {
    "benchmarks/dhrystone": 600.0,
    "benchmarks/whetstone": 40000.0,
    "libtests/crypt01": 4000.0,
    "sptests/sprbtree01": 600.0,
}

# group/name -> (exe, standard input, extra runner arguments, the
# pattern the console must match).  The interrupt-driven console takes
# the input at the runner's pace; the polled one reads a character a
# tick (10 ms), so it is fed one every 20 ms.
RX_INPUT = HARNESS / "rx" / "input.txt"
RX_EXPECT = re.compile(r"got: \[hello rx 12345\]")
HARNESS_TESTS = {
    "harness/rx-interrupt": (HARNESS / "rx" / "rx-interrupt.exe", RX_INPUT, [],
                             RX_EXPECT),
    "harness/rx-polled": (HARNESS / "rx" / "rx-polled.exe", RX_INPUT,
                          ["--turn", "0.02"], RX_EXPECT),
}

STATE = re.compile(r"\*\*\* TEST STATE: (\S+)")
END = re.compile(r"\*\*\* END OF TEST ")
BEGIN = re.compile(r"\*\*\* BEGIN OF TEST ")
STOPPED = re.compile(r"mc68331: stopped cycle=(\d+) instructions=(\d+) reason=(\S+)")
FATAL = re.compile(r"(fatal|Fatal|FATAL).*")


def tests(filter_regex):
    """Every runnable test program, as (group, name, exe)."""
    found = []
    for exe in sorted((BUILD / "testsuites").rglob("*.exe")):
        if exe.name.endswith(".norun.exe"):
            continue
        name = exe.name[: -len(".exe")]
        group = exe.parent.name
        if filter_regex and not re.search(filter_regex, f"{group}/{name}"):
            continue
        found.append((group, name, exe))
    for key, (exe, _, _, _) in HARNESS_TESTS.items():
        if filter_regex and not re.search(filter_regex, key):
            continue
        group, name = key.split("/")
        found.append((group, name, exe))
    return found


def run_one(group, name, exe, out_dir, seconds):
    image_dir = HARNESS / "images" / group
    image_dir.mkdir(parents=True, exist_ok=True)
    image = image_dir / f"{name}.bin"
    subprocess.run([OBJCOPY, "-O", "binary", exe, image], check=True)
    budget = SECONDS.get(f"{group}/{name}", seconds)
    stdin_path, extra, expect = None, [], None
    if f"{group}/{name}" in HARNESS_TESTS:
        _, stdin_path, extra, expect = HARNESS_TESTS[f"{group}/{name}"]
    command = [
        RUNNER, BOARD, "--firmware", image, "--bind", "console=stdio",
        "--seconds", str(budget), *extra,
    ]
    with open(stdin_path or os.devnull, "rb") as stdin:
        result = subprocess.run(
            command, stdin=stdin, capture_output=True,
            cwd=HARNESS, timeout=3600,
        )
    console = result.stdout.decode("latin-1")
    runner = result.stderr.decode("latin-1")
    log = out_dir / group / f"{name}.out"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(console + "\n--- mc683xx-run ---\n" + runner
                   + f"exit status {result.returncode}\n")
    state = STATE.search(console)
    state = state.group(1) if state else "-"
    stopped = STOPPED.search(runner)
    reason = stopped.group(3) if stopped else "?"
    seconds_run = (int(stopped.group(1)) / 16777216.0) if stopped else 0.0
    ended = bool(END.search(console))
    if expect and not expect.search(console):
        ended = False
    if result.returncode == EXIT_HALTED and reason == "halted" and ended:
        outcome = "PASS"
    elif result.returncode == EXIT_BUDGET and reason == "budget":
        outcome = "HANG"
    else:
        outcome = "FAIL"
    if outcome != "PASS" and state == "EXPECTED_FAIL":
        outcome = "XFAIL"
    if not BEGIN.search(console):
        note = "no banner"
    elif ended and outcome != "PASS":
        note = "END seen"
    else:
        fatal = FATAL.search(console)
        note = fatal.group(0)[:60] if fatal else ""
    return (group, name, outcome, state, reason, result.returncode,
            f"{seconds_run:.2f}", budget, note)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=os.cpu_count())
    parser.add_argument("--seconds", type=float, default=DEFAULT_SECONDS)
    parser.add_argument("--filter")
    parser.add_argument("--out", type=Path, default=HARNESS / "results")
    arguments = parser.parse_args()
    out_dir = arguments.out
    out_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(["make", "-s", "-C", HARNESS / "rx"], check=True)
    selected = tests(arguments.filter)
    rows = []
    with concurrent.futures.ThreadPoolExecutor(arguments.jobs) as pool:
        futures = [
            pool.submit(run_one, group, name, exe, out_dir, arguments.seconds)
            for group, name, exe in selected
        ]
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows.append(row)
            print("\t".join(str(field) for field in row[:4]), flush=True)
    rows.sort()
    header = ("group", "test", "outcome", "state", "reason", "exit",
              "board_s", "budget_s", "note")
    with open(out_dir / "results.tsv", "w") as tsv:
        tsv.write("\t".join(header) + "\n")
        for row in rows:
            tsv.write("\t".join(str(field) for field in row) + "\n")
    totals = {}
    for row in rows:
        totals[row[2]] = totals.get(row[2], 0) + 1
    with open(out_dir / "results.md", "w") as md:
        md.write("# gen68331 on mc683xx: test results\n\n")
        md.write(", ".join(f"{k} {v}" for k, v in sorted(totals.items()))
                 + f", total {len(rows)}\n\n")
        md.write("| " + " | ".join(header) + " |\n")
        md.write("|" + "---|" * len(header) + "\n")
        for row in rows:
            md.write("| " + " | ".join(str(field) for field in row) + " |\n")
    print(totals, file=sys.stderr)


if __name__ == "__main__":
    main()
