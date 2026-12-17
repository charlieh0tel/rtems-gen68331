#!/usr/bin/env python3

# SPDX-License-Identifier: BSD-2-Clause
#
# Copyright (C) 2026 Christopher Hoover
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
# 1. Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
# 2. Redistributions in binary form must reproduce the above copyright
#    notice, this list of conditions and the following disclaimer in the
#    documentation and/or other materials provided with the distribution.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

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
    HANG  the budget ran out (reason=budget, exit status 0), or the
          run took more than TIMEOUT of real time and was killed
          (reason=timeout)
    XFAIL a FAIL of a test whose state is EXPECTED_FAIL, if the BSP
          halted the CPU (exit status 3); a HANG, a fault or a failed
          runner is never expected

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
DIR/results.tsv, DIR/results.md.  DIR is out/ by default; the tables in
results/ are the record of the last complete run, which --out results
replaces.

Exit status:

    0  every test run was a PASS or an XFAIL
    1  at least one was a FAIL or a HANG
    2  the tests could not be run, or no test was selected: the message
       says why, and results.tsv and results.md are not written
"""

import argparse
import concurrent.futures
import os
import re
import signal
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

# Our own exit statuses.
EXIT_OK = 0
EXIT_FAILED = 1
EXIT_NOT_RUN = 2

# The most real time a run may take, in seconds: whetstone takes about
# 1000 on a fast core.
TIMEOUT = 7200.0

DEFAULT_SECONDS = 120.0
# Board-time budgets for tests that need more than the default.
SECONDS = {
    "benchmarks/dhrystone": 600.0,
    "benchmarks/whetstone": 40000.0,
    "libtests/crypt01": 4000.0,
    "sptests/sprbtree01": 600.0,
}


class HarnessError(Exception):
    """The tests could not be run."""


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


def check_tools() -> None:
    """Checks that objcopy and the runner can be run."""
    for tool, variable in ((OBJCOPY, "RTEMS_TOOLCHAIN"),
                           (RUNNER, "MC683XX_RUN")):
        if not (tool.is_file() and os.access(tool, os.X_OK)):
            raise HarnessError(
                f"{tool} is missing or not executable (see {variable})")


def build_rx() -> None:
    """Brings the harness's own tests up to date."""
    # The same paths, since make would take relative ones from rx/.
    environment = os.environ | {
        "RTEMS_TOOLCHAIN": str(TOOLCHAIN),
        "RTEMS_SOURCE": str(SOURCE),
        "RTEMS_BUILD": str(BUILD),
    }
    status = subprocess.run(["make", "-s", "-C", HARNESS / "rx"],
                            env=environment).returncode
    if status != 0:
        raise HarnessError(f"make in {HARNESS / 'rx'} failed, status {status}")


def tests(filter_regex: str | None) -> list[Test]:
    """Every runnable test program whose group/name the regex matches."""
    found = [
        Test(exe.parent.name, exe.name[: -len(".exe")], exe)
        for exe in sorted((BUILD / "testsuites").rglob("*.exe"))
        if not exe.name.endswith(".norun.exe")
    ]
    if not found:
        raise HarnessError(
            f"no test programs in {BUILD / 'testsuites'} (see RTEMS_BUILD)")
    found.extend(HARNESS_TESTS)
    selected = [test for test in found
                if not filter_regex or re.search(filter_regex, test.key)]
    if not selected:
        raise HarnessError(f"no test matches --filter {filter_regex!r}")
    return selected


def judge(test: Test, budget: float, console: str, runner: str,
          status: int, timed_out: bool) -> Row:
    """The result of a run, from its output and how it ended."""
    state_line = STATE.search(console)
    state = state_line.group(1) if state_line else "-"
    stopped = STOPPED.search(runner)
    if timed_out:
        reason = "timeout"
    else:
        reason = stopped.group(3) if stopped else "?"
    seconds_run = (int(stopped.group(1)) / 16777216.0) if stopped else 0.0
    ended = bool(END.search(console))
    if test.expect and not test.expect.search(console):
        ended = False
    if timed_out:
        outcome = "HANG"
    elif status == EXIT_HALTED and reason == "halted" and ended:
        outcome = "PASS"
    elif status == EXIT_BUDGET and reason == "budget":
        outcome = "HANG"
    else:
        outcome = "FAIL"
    if (outcome == "FAIL" and state == "EXPECTED_FAIL"
            and status == EXIT_HALTED and reason == "halted"):
        outcome = "XFAIL"
    if not stopped and not timed_out and runner.strip():
        # The runner failed, and its last line says why.
        note = " ".join(runner.strip().splitlines()[-1].split())
    elif not BEGIN.search(console):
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
    objcopy = subprocess.run([OBJCOPY, "-O", "binary", test.exe, image],
                             capture_output=True, text=True)
    if objcopy.returncode != 0:
        raise HarnessError(f"objcopy failed on {test.exe}, status "
                           f"{objcopy.returncode}: {objcopy.stderr.strip()}")
    budget = SECONDS.get(test.key, seconds)
    command: list[str | Path] = [
        RUNNER, BOARD, "--firmware", image, "--bind", "console=stdio",
        "--seconds", str(budget), *test.runner_arguments,
    ]
    timed_out = False
    with open(test.stdin, "rb") as stdin:
        try:
            result = subprocess.run(
                command, stdin=stdin, capture_output=True,
                cwd=HARNESS, timeout=TIMEOUT,
            )
            stdout, stderr = result.stdout, result.stderr
            status = result.returncode
        except subprocess.TimeoutExpired as expired:
            timed_out = True
            stdout, stderr = expired.stdout or b"", expired.stderr or b""
            status = -signal.SIGKILL
    console = stdout.decode("latin-1")
    runner = stderr.decode("latin-1")
    log = out_dir / test.group / f"{test.name}.out"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(console + "\n--- mc683xx-run ---\n" + runner
                   + (f"killed after {TIMEOUT:.0f} s\n" if timed_out else "")
                   + f"exit status {status}\n")
    return judge(test, budget, console, runner, status, timed_out)


def run_all(selected: list[Test], out_dir: Path, jobs: int | None,
            seconds: float) -> list[Row]:
    """Runs the tests, printing each result as it comes."""
    rows: list[Row] = []
    with concurrent.futures.ThreadPoolExecutor(jobs) as pool:
        futures = [pool.submit(run_one, test, out_dir, seconds)
                   for test in selected]
        try:
            for future in concurrent.futures.as_completed(futures):
                row = future.result()
                rows.append(row)
                print("\t".join(row.fields()[:4]), flush=True)
        except (HarnessError, OSError):
            # Leaving the pool still waits for the runs in progress.
            pool.shutdown(wait=False, cancel_futures=True)
            raise
    rows.sort()
    return rows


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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=os.cpu_count())
    parser.add_argument("--seconds", type=float, default=DEFAULT_SECONDS)
    parser.add_argument("--filter")
    parser.add_argument("--out", type=Path, default=HARNESS / "out")
    arguments = parser.parse_args()
    out_dir: Path = arguments.out
    try:
        check_tools()
        selected = tests(arguments.filter)
        build_rx()
        out_dir.mkdir(parents=True, exist_ok=True)
        rows = run_all(selected, out_dir, arguments.jobs, arguments.seconds)
        write_results(rows, out_dir)
    except (HarnessError, OSError) as error:
        print(f"run-tests.py: {error}", file=sys.stderr)
        return EXIT_NOT_RUN
    print(count_outcomes(rows), file=sys.stderr)
    failed = [row for row in rows if row.outcome in ("FAIL", "HANG")]
    for row in failed:
        print(f"{row.outcome} {row.group}/{row.test}: {row.note or row.reason}",
              file=sys.stderr)
    return EXIT_FAILED if failed else EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
