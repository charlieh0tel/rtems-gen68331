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
  `mc683xx` has 14 commits adding `bsps/m68k/gen68331` (a copy of
  mrm332, then fixes) and one cpukit termios fix (20ffaeb70b,
  canonical reads wait from the first open; upstream issue #3790,
  unmerged).  `git log 6.3..mc683xx`.  mrm332 is stock.
- `toolchain/`: the RSB 6.3 toolchain (`toolchain/bin/m68k-rtems6-*`,
  GCC 13.3) and the installed gen68331 BSP, not on PATH.  The `rsb/`
  clone built it; `logs/` has the build logs.
- `runner/bin/mc683xx-run`: the runner, 0.9.2, which run-tests.py uses
  by default.  In `../mc683xx`, with CARGO_TARGET_DIR set outside that
  repo: `cargo install --locked --no-track --path crates/mc68331-run
  --root <this directory>/runner` (about 40 s).
- `harness/`: `gen68331.toml` (board file),
  `Makefile` (sample images), `run-tests.py` (the full testsuite,
  parallel, PASS/XFAIL/FAIL/HANG), `rx/` (SCI receive tests), `shim/`,
  `repro/` (e.g. `truncdfsf2.c`), `results/`, `images/`.
- `ISSUES.md`: each BSP problem with its symptom, cause and fixing
  commit.  Its "Open" list has nothing blocking.
- `mc683xx-bugs.md`: suspected emulator bugs.  None were found; it
  lists what was exercised.
- `notes/rtems-bringup.md`: the original research (BSP survey, map,
  plan, step 0 and 3 results, the gen68331 commit table, testsuite
  totals).  `notes/rtems/` holds the step-0 bare-metal shim/hello and
  the mrm332 build notes.  Copied from mc683xx's
  `.claude/scratch/`, which stays as well.

## State

- Testsuite on `mc683xx-run` 0.9.2, 2026-12-16: 542 run, 532 PASS, 10
  XFAIL, 0 FAIL, 0 HANG (about 10 min wall at 18 jobs, whetstone with
  its 9739 s of board time included).
- Owner decisions already made: the double-bus-fault halt ends a run
  (exit 3, no runner flag); RAM starts at 0x1000; the system clock
  defaults to 16.777216 MHz; the console defaults to 9600 baud with an
  option to change it; there is an option for a polled console.

## Rebuilding RTEMS

After a BSP change, with `toolchain/bin` on PATH for that shell only,
in `rtems/` (about 25 s in all on 20 cores).  The polled build comes
first, since waf remembers the last one configured:

    root=$(cd .. && pwd)
    ./waf configure --prefix="$root/toolchain" \
        --out="$root/harness/rx/build-polled" \
        --rtems-config="$root/harness/rx/config-polled.ini" && ./waf
    ./waf configure --prefix="$root/toolchain" \
        --rtems-config="$root/harness/config.ini" && ./waf && ./waf install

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
- CI pins mc683xx-run 0.9.2.  Raise the pin deliberately, in its own
  commit, with the testsuite rerun.
- The harness's paths are configurable, and it runs in CI.  CI builds
  the toolchain from source once and caches it, and runs the complete
  testsuite, whetstone included, on every push.
- The mc683xx example uses prebuilt images (hello, ticker and the rx
  test) with license notices and rebuild steps.  The mc683xx session
  adds it; this one supplies the images, board file and expected
  output.
- The installed mrm332 build is dropped; its source stays stock.

AGENTS.md says which pushes need the owner's yes.  After a BSP change,
push the fork before a commit here that moves the submodule.

## Next

1. A build script: the toolchain (RSB 6.3, commit in
   `notes/rtems/build.md`), the runner, and both RTEMS builds.
2. `README.md`.
3. CI (GitHub Actions): the toolchain built once and cached, then the
   complete testsuite.  mc683xx's README says the runner installs with
   `cargo install mc683xx-run`; pin the version.
4. `run-tests.py`: types, mypy strict.
5. Standard license headers on this repo's own files, and a LICENSE.
6. The mc683xx example: hand the mc683xx session the hello, ticker and
   rx images, the board file, the expected output, license notices and
   rebuild steps.
7. Review the notes, licenses and paths, then ask the owner about
   making this repo public.

## Rules

`AGENTS.md` here holds the standing rules.  mc683xx's own are in
`/home/ch/src/mc683xx/AGENTS.md`.  The mc683xx session (named
`mc683xx`) can answer questions about the emulator, the runner and the
board files.  The new repo carries `AGENTS.md`.
