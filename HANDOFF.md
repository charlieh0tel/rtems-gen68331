# RTEMS on mc683xx: handoff

2026-12-16.  The state of the work, for the next session.  The owner
wants it in good shape.

## Goal (owner, 2026-12-16)

1. **Its own GitHub repo**, `rtems-gen68331`: the harness, the board
   file, a build script, CI and docs, with the RTEMS fork that holds
   the BSP as a submodule (Decisions, below).
2. **An example in mc683xx**: a board file plus a gated test that runs
   an RTEMS image (`make rtems` or similar).  This touches the mc683xx
   repo, so work out with the owner which session does it.
3. **Local tidy**: nothing lives only in scratch or in an agent's
   memory.  Everything is in a git repo with a README.

Upstreaming to RTEMS is for later, if at all (owner, 2026-12-16): keep
the `mc683xx` branch to clean RTEMS commits so that it stays possible.

## Where things are

- `rtems/`: the RTEMS fork, a submodule: `origin` is
  `charlieh0tel/rtems`, and RTEMS's own repo is the remote `upstream`
  in the original clone.  Based on tag 6.3 (de23ff5960); its branch
  `mc683xx` has 27 commits adding `bsps/m68k/gen68331` (a copy of
  mrm332, then fixes) and one cpukit termios fix (20ffaeb70b,
  canonical reads wait from the first open; upstream issue #3790,
  unmerged).  `git log 6.3..mc683xx`.  mrm332 is stock.
- `toolchain/`: the RSB 6.3 toolchain (`toolchain/bin/m68k-rtems6-*`,
  GCC 13.3) and the installed gen68331 BSP, not on PATH.  The `rsb/`
  clone built it; `logs/` has the build logs.
- `runner/bin/mc683xx-run`: the runner, 0.9.2, which run-tests.py uses
  by default (`build.sh runner`).
- `harness/`: `gen68331.toml` (board file),
  `Makefile` (sample images), `run-tests.py` (the full testsuite,
  parallel, PASS/XFAIL/FAIL/HANG), `rx/` (SCI receive tests),
  `repro/` (e.g. `truncdfsf2.c`), `results/`, `images/`.
- `ISSUES.md`: each BSP problem with its symptom, cause and fixing
  commit, and what is open.
- `mc683xx-bugs.md`: suspected emulator bugs.  None were found; it
  lists what was exercised.
- `notes/bringup.md`: why the BSP starts from mrm332, and the choices
  since.  `notes/hardware.md`: what a real board needs.
  `notes/build.md`: the toolchain's versions, time and disk.

## State

- Testsuite on `mc683xx-run` 0.9.2, 2026-12-16: 542 run, 526 PASS, 16
  XFAIL, 0 FAIL, 0 HANG (14 min wall at 20 jobs, whetstone with
  its 16437 s of board time included).
- Owner decisions already made: the double-bus-fault halt ends a run
  (exit 3, no runner flag); RAM starts at 0x1000; the system clock
  defaults to 16.777216 MHz; the console defaults to 9600 baud with an
  option to change it; there is an option for a polled console.

## Rebuilding RTEMS

After a BSP change, `./build.sh rtems` (about 25 s on 20 cores), then
`./build.sh test`.  To record a complete run, `./build.sh test --out
harness/results`, and commit its two tables.

`toolchain/` was RSB's `--prefix=$HOME/src/rtems/6` until 2026-12-16.
GCC finds its own files after the move; libtool's `.la` files still
name the old path, and nothing here uses them.

## Decisions (owner, 2026-12-16)

- Two repos: `rtems-gen68331` (this directory) and an RTEMS fork,
  `rtems`, branch `mc683xx`, as its submodule at `rtems/`.  RTEMS stays
  at 6.3.
- The fork is public (2026-12-16), so CI reads the submodule with no
  key.  `rtems-gen68331` is private until a review of the notes,
  licenses and paths.
- Work moved from `~/src/rtems` to `~/src/rtems-gen68331` on
  2026-12-16, with the toolchain, runner, `rsb/` and `logs/`.  The owner
  approved deleting the old directory and `~/src/rtems-fork`, a spare
  clone of the fork: do it from a session that is not running in them,
  once the testsuite passes here and neither holds unpushed work.
- This repo's own files are BSD-2-Clause, Copyright (C) 2026
  Christopher Hoover; files derived from RTEMS keep their notices.
- `rtems-gen68331` goes public as soon as CI passes and the docs are
  merged (Next): the owner has said yes, no more asking.
- spintrcritical01 to 05 stay expected failures, and long ticks work
  rather than being refused.
- CI pins mc683xx-run 0.9.2.  Raise the pin deliberately, in its own
  commit, with the testsuite rerun.
- The harness's paths are configurable, and it runs in CI.  CI builds
  the toolchain from source once and caches it, and runs the complete
  testsuite, whetstone included, on every push.
- The mc683xx example uses prebuilt images (hello, ticker and the rx
  test) with license notices and rebuild steps.  The mc683xx session
  adds it; this one supplies the images, board file and expected
  output.
- All that the review of the BSP against the manuals found was to be
  fixed before the example goes out, and is (`ISSUES.md`, 14 to 25).  RAM
  is on two selects, CS0 the upper byte and CS1 the lower; the wait
  states are options, ROM 1 and RAM 0; ports E and F keep their reset
  values; baud rates and ticks the hardware cannot do are errors.  The
  review's test programs are in `logs/bsp-review/`, ignored by git.
- The installed mrm332 build is dropped; its source stays stock.

AGENTS.md says which pushes need the owner's yes.  After a BSP change,
push the fork before a commit here that moves the submodule.

## Next

1. CI's first complete run.  The toolchain build there is the part that
   could not be tried here: its time (6 hour job limit), disk and
   package list.  GitHub drops a cache unused for 7 days, and the next
   push then rebuilds it.
2. The mc683xx example: hand `example/` to the mc683xx session.  It
   ships `NOTICE` and the GPL-2.0 text (owner).
3. Before this repo goes public (owner): keep the git history; move the
   lasting parts of this file to `README.md`, delete it, and update
   `AGENTS.md`.

## Rules

`AGENTS.md` here holds the standing rules.  mc683xx's own are in
`/home/ch/src/mc683xx/AGENTS.md`.  The mc683xx session (named
`mc683xx`) can answer questions about the emulator, the runner and the
board files.  The new repo carries `AGENTS.md`.
