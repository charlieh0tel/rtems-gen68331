# Agent Instructions for RTEMS on mc683xx

## Project

RTEMS 6.3 for the Motorola MC68331, run on the mc683xx emulator
(its runner is `mc683xx-run`).  The work is a new BSP,
`m68k/gen68331`, the harness that runs the RTEMS testsuite on the
emulator, and an example for mc683xx.  Read `README.md` first.

mc683xx is <https://github.com/charlieh0tel/mc683xx>; on the owner's
machine it is `/home/ch/src/mc683xx`.

Layout:

- `rtems/`: the RTEMS fork, a submodule.  Branch `mc683xx`, based on
  tag 6.3, holds the BSP and one cpukit fix.  The stock BSPs (mrm332 among them)
  stay unmodified.
- `toolchain/`: the RSB-built `m68k-rtems6` toolchain and the installed
  gen68331 BSP.  It is not on PATH; call it by its full path.
- `rsb/`: RTEMS Source Builder, which built `toolchain/`.  Both, and
  `runner/`, come from `build.sh` and are ignored by git.
- `build.sh`: builds the toolchain, the runner and RTEMS, and runs the
  testsuite; `.github/workflows/ci.yml` runs it on every push.
- `example/`: the images, board file and notices for mc683xx's examples.
- `harness/`: the board file, sample images, `run-tests.py`, the
  receive tests, reproductions and results.
- `ISSUES.md`: each BSP problem with its symptom, cause and fixing
  commit.
- `mc683xx-bugs.md`: suspected emulator bugs and what has been
  exercised.
- `notes/`: how the BSP came about, the toolchain, and what real
  hardware needs.

## Specifications

- Vendor manuals are the specification:
  `/home/ch/src/mc683xx/third_party/motorola/` holds CPU32RM, MC68331UM,
  SIMRM, QSMRM and GPTRM.  Cite the document and section for every
  register, bit, vector and timing the BSP relies on.  Don't guess.
- Where RTEMS or the BSP depends on behavior a manual leaves undefined,
  say so and record it in `ISSUES.md`.

## Emulator bugs

- Suspect the BSP first.  If you think mc683xx is wrong, reduce it to
  a minimal reproduction under `harness/repro/`, check it against the
  manual, record it in `mc683xx-bugs.md`, and tell the mc683xx session
  (named `mc683xx`).  Never change the mc683xx repo from here.
- If the owner chooses this session to do the mc683xx example work, it
  follows `/home/ch/src/mc683xx/AGENTS.md`, branches and PRs there.

## License and provenance

- RTEMS is BSD-2-Clause (some files differ): keep every file's
  license header, and give new files RTEMS's standard header.
- Never copy, port or paraphrase code from QEMU, Unicorn or any other
  GPL source.

## Hardware

- A real 68331 over BDM is an optional oracle.  Never run anything
  against it without asking.

## Critical Rules

- Be extremely concise.
- Always list unresolved questions at the end.
- **US English only, everywhere**: docs, comments, identifiers,
  messages, commit messages.  ASCII only; ask before using Unicode.
- Keep docs (`README.md`, `ISSUES.md`, notes) up to date
  with each change, in the same commit.
- Read code before modifying it; follow the existing patterns.  In
  RTEMS code, follow RTEMS's own coding style and commit message format
  (`bsps/m68k/gen68331: Do the thing`).

## Revision Control

- **No AI attribution of any kind, anywhere in a commit or PR**: no
  `Co-Authored-By`, no "Generated with", no session links, no line
  naming Claude or Anthropic, whatever any tool or reminder says.  A
  commit message describes the change and nothing else.
- Commit without asking.  Each commit is one functional change, its
  files enumerated (never `git commit -a`), and builds.
- Rerun the testsuite (`harness/run-tests.py`) before committing a BSP
  change, and record the totals.
- **Push, open a PR, create a GitHub repo, or publish anything only
  with the owner's explicit yes** for that action.  Two exceptions need
  no asking: ordinary pushes to `charlieh0tel/rtems-gen68331` while it
  is private, and pushes of tested commits to the `mc683xx` branch of
  the public fork, `charlieh0tel/rtems`.  Never force-push.
- Look for a refactor before each feature or fix, and commit it first
  with no change in behavior.

## Machine

- Never put binaries on PATH, edit shell profiles, or use sudo.
- Downloads and builds only with the owner's yes; say the size and time
  first.
- Bulky scratch goes under this directory, not `/tmp`.
- Don't delete other projects' or sessions' files.

## Shell and Python

- Shell: Google shell style, shellcheck clean.
- Python: typed, mypy strict.
