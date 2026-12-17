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
(the runner; by default runner/bin/mc683xx-run).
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
from typing import NamedTuple

HARNESS = Path(__file__).resolve().parent
ROOT = HARNESS.parent


def configured(variable: str, default: Path) -> Path:
    """The path the environment variable gives, or the default."""
    return Path(os.environ.get(variable) or default).resolve()


# paths.mk has the same variables and defaults for the Makefiles.
TOOLCHAIN = configured("RTEMS_TOOLCHAIN", ROOT / "toolchain")
SOURCE = configured("RTEMS_SOURCE", ROOT / "rtems")
BUILD = configured("RTEMS_BUILD", SOURCE / "build/m68k/gen68331")
OBJCOPY = TOOLCHAIN / "bin/m68k-rtems6-objcopy"
RUNNER = configured("MC683XX_RUN",
                    ROOT / "runner/bin/mc683xx-run")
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


class Test(NamedTuple):
    """A test program, and how to run it."""

    group: str
    name: str
    exe: Path
    # Standard input, extra runner arguments, and a pattern the console
    # must match for a PASS.
    stdin: Path = Path(os.devnull)
    runner_arguments: tuple[str, ...] = ()
    expect: re.Pattern[str] | None = None

    @property
    def key(self) -> str:
        return f"{self.group}/{self.name}"


class Row(NamedTuple):
    """A test's result: a row of results.tsv and results.md."""

    group: str
    test: str
    outcome: str
    state: str
    reason: str
    exit: int
    board_s: str
    budget_s: float
    note: str

    def fields(self) -> list[str]:
        return [str(field) for field in self]


# The interrupt-driven console takes the input at the runner's pace; the
# polled one reads a character a tick (10 ms), so it is fed one every
# 20 ms.
RX_INPUT = HARNESS / "rx" / "input.txt"
RX_EXPECT = re.compile(r"got: \[hello rx 12345\]")
HARNESS_TESTS = (
    Test("harness", "rx-interrupt", HARNESS / "rx" / "rx-interrupt.exe",
         stdin=RX_INPUT, expect=RX_EXPECT),
    Test("harness", "rx-polled", HARNESS / "rx" / "rx-polled.exe",
         stdin=RX_INPUT, runner_arguments=("--turn", "0.02"),
         expect=RX_EXPECT),
)

STATE = re.compile(r"\*\*\* TEST STATE: (\S+)")
END = re.compile(r"\*\*\* END OF TEST ")
BEGIN = re.compile(r"\*\*\* BEGIN OF TEST ")
STOPPED = re.compile(r"mc68331: stopped cycle=(\d+) instructions=(\d+) reason=(\S+)")
FATAL = re.compile(r"(fatal|Fatal|FATAL).*")


def tests(filter_regex: str | None) -> list[Test]:
    """Every runnable test program whose group/name the regex matches."""
    found = [
        Test(exe.parent.name, exe.name[: -len(".exe")], exe)
        for exe in sorted((BUILD / "testsuites").rglob("*.exe"))
        if not exe.name.endswith(".norun.exe")
    ]
    found.extend(HARNESS_TESTS)
    return [test for test in found
            if not filter_regex or re.search(filter_regex, test.key)]


def judge(test: Test, budget: float, console: str, runner: str,
          status: int) -> Row:
    """The result of a run, from its output and exit status."""
    state_line = STATE.search(console)
    state = state_line.group(1) if state_line else "-"
    stopped = STOPPED.search(runner)
    reason = stopped.group(3) if stopped else "?"
    seconds_run = (int(stopped.group(1)) / 16777216.0) if stopped else 0.0
    ended = bool(END.search(console))
    if test.expect and not test.expect.search(console):
        ended = False
    if status == EXIT_HALTED and reason == "halted" and ended:
        outcome = "PASS"
    elif status == EXIT_BUDGET and reason == "budget":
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
    return Row(test.group, test.name, outcome, state, reason, status,
               f"{seconds_run:.2f}", budget, note)


def run_one(test: Test, out_dir: Path, seconds: float) -> Row:
    """Packs and runs one test, and writes its .out file."""
    image_dir = HARNESS / "images" / test.group
    image_dir.mkdir(parents=True, exist_ok=True)
    image = image_dir / f"{test.name}.bin"
    subprocess.run([OBJCOPY, "-O", "binary", test.exe, image], check=True)
    budget = SECONDS.get(test.key, seconds)
    command: list[str | Path] = [
        RUNNER, BOARD, "--firmware", image, "--bind", "console=stdio",
        "--seconds", str(budget), *test.runner_arguments,
    ]
    with open(test.stdin, "rb") as stdin:
        result = subprocess.run(
            command, stdin=stdin, capture_output=True,
            cwd=HARNESS, timeout=3600,
        )
    console = result.stdout.decode("latin-1")
    runner = result.stderr.decode("latin-1")
    log = out_dir / test.group / f"{test.name}.out"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(console + "\n--- mc683xx-run ---\n" + runner
                   + f"exit status {result.returncode}\n")
    return judge(test, budget, console, runner, result.returncode)


def count_outcomes(rows: list[Row]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for row in rows:
        totals[row.outcome] = totals.get(row.outcome, 0) + 1
    return totals


def write_results(rows: list[Row], out_dir: Path) -> None:
    """Writes results.tsv and results.md."""
    with open(out_dir / "results.tsv", "w") as tsv:
        tsv.write("\t".join(Row._fields) + "\n")
        for row in rows:
            tsv.write("\t".join(row.fields()) + "\n")
    with open(out_dir / "results.md", "w") as md:
        md.write("# gen68331 on mc683xx: test results\n\n")
        md.write(", ".join(f"{k} {v}"
                           for k, v in sorted(count_outcomes(rows).items()))
                 + f", total {len(rows)}\n\n")
        md.write("| " + " | ".join(Row._fields) + " |\n")
        md.write("|" + "---|" * len(Row._fields) + "\n")
        for row in rows:
            md.write("| " + " | ".join(row.fields()) + " |\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=os.cpu_count())
    parser.add_argument("--seconds", type=float, default=DEFAULT_SECONDS)
    parser.add_argument("--filter")
    parser.add_argument("--out", type=Path, default=HARNESS / "results")
    arguments = parser.parse_args()
    out_dir: Path = arguments.out
    out_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(["make", "-s", "-C", HARNESS / "rx"], check=True)
    selected = tests(arguments.filter)
    rows: list[Row] = []
    with concurrent.futures.ThreadPoolExecutor(arguments.jobs) as pool:
        futures = [
            pool.submit(run_one, test, out_dir, arguments.seconds)
            for test in selected
        ]
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows.append(row)
            print("\t".join(row.fields()[:4]), flush=True)
    rows.sort()
    write_results(rows, out_dir)
    print(count_outcomes(rows), file=sys.stderr)


if __name__ == "__main__":
    main()
