# rtems-gen68331

RTEMS 6.3 on the Motorola MC68331: a build script, a test harness and
notes for `m68k/gen68331`, a BSP for a generic MC68331 board.  The
testsuite runs on the [mc683xx](https://github.com/charlieh0tel/mc683xx)
emulator.  **It has not run on a real MC68331.**  The BSP was reviewed
against Motorola's manuals; `ISSUES.md` has what that found and fixed.

The BSP itself is in a fork of RTEMS,
[charlieh0tel/rtems](https://github.com/charlieh0tel/rtems), branch
`mc683xx`: tag 6.3, the BSP, and one fix to the termios code (canonical
reads wait from the first open, RTEMS issue #3790) with its test.  It is
the submodule `rtems/` here.  RTEMS stays at 6.3.  The other BSPs are
unchanged, and the branch is kept to clean RTEMS commits, so that they
could go to RTEMS some day.

## The board

| | |
| --- | --- |
| CPU | MC68331 (CPU32) at 16.78 MHz, 32.768 kHz reference |
| ROM | 512 Kbyte on CSBOOT, at 0x80000 once started; vectors at offset 0 |
| RAM | 512 Kbyte, 16 bits wide, at 0: the upper byte on CS0, the lower on CS1 |
| Console | The SCI, 9600 baud 8N1, interrupt-driven or polled |

It needs no monitor: the BSP starts from reset.  The clocks, the
memories' wait states, the baud rate and the polled console are BSP
options; `rtems/bsps/m68k/gen68331/README.md` says more, with the access
times the memories need, and
`harness/gen68331.toml` is the board file for mc683xx.

## Building

```text
git clone --recurse-submodules https://github.com/charlieh0tel/rtems-gen68331.git
cd rtems-gen68331
./build.sh all
```

That builds the `m68k-rtems6` toolchain from source with RTEMS Source
Builder (about 27 minutes on 20 cores, about 10 GB of disk while it
builds and 2.4 GB after), installs the mc683xx runner from crates.io,
builds RTEMS and runs the testsuite.  All of it is installed in this
directory, not on PATH.  `./build.sh help` lists the separate steps, the packages
Ubuntu needs, and the variables that point at a toolchain or runner
elsewhere.

## Running a program

```text
make -C harness samples
cd harness
../runner/bin/mc683xx-run gen68331.toml --firmware images/ticker.bin \
    --bind console=stdio </dev/null
```

An image is a program's `objcopy -O binary`.  When a program ends, the
BSP halts the CPU, and the runner exits with status 3 and
`reason=halted`.

## Testing

`./build.sh test` runs RTEMS's testsuite and two tests of serial input.
It takes 10 to 17 minutes on 20 cores, most of it one benchmark; leave
that out with `--filter '^(?!benchmarks/whetstone$)'`.

On mc683xx 0.9.2: 542 tests, 526 pass, 16 expected failures, none
failed, none hung.  `harness/results/results.md` has each one, and
`harness/run-tests.py` starts with what the outcomes mean.  A run writes
to `harness/out/`.

## Changing the BSP

1. Edit `rtems/`, then `./build.sh rtems` (about 25 s on 20 cores) and
   `./build.sh test`.
2. Record a complete run with `./build.sh test --out harness/results`,
   and commit `results.md` and `results.tsv`.  CI fails if its outcomes
   differ from these.
3. Push the fork before a commit here that moves the submodule.

CI runs the complete testsuite on every push.  It builds the toolchain
once and caches it; GitHub drops a cache unused for 7 days, and the next
push then takes over an hour more.  CI and `build.sh` pin the runner to
mc683xx 0.9.2: raise that in a commit of its own, with the testsuite
rerun.  After a change to the BSP, rebuild `example/` too (its
`README.md`).

## What is here

| Path | What |
| --- | --- |
| `build.sh` | Builds the toolchain, the runner and RTEMS; runs the testsuite |
| `rtems/` | The RTEMS fork with the BSP (submodule) |
| `harness/` | The board file, the test runner, the serial tests, reproductions, results |
| `example/` | Prebuilt images and a board file for mc683xx's examples |
| `ISSUES.md` | Each problem found in the BSP: symptom, cause, fix |
| `mc683xx-bugs.md` | Suspected emulator bugs (none found) and what was exercised |
| `notes/` | How the BSP came about, the toolchain, and what real hardware needs |

## License

BSD-2-Clause (`LICENSE`), except where a file says otherwise.  RTEMS has
its own licenses, and the images in `example/` carry code under several:
see `example/NOTICE`.
