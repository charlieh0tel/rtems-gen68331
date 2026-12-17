# RTEMS 6.3 m68k toolchain and mrm332 build

2026-11-23.  Everything under `~/src/rtems/`; nothing on PATH, no
profile edits, no sudo.  BSP unmodified (6.3 built, no 6.1 fallback
needed).

`toolchain/` was called `6/` until 2026-12-16, when the mrm332 build
and install were also deleted; the source is stock and can be rebuilt.

## Outputs

- `~/src/rtems/rtems/build/m68k/mrm332/testsuites/samples/hello.exe`
  (ELF, CPU32, 1.8 MB with debug info).
- `~/src/rtems/rtems/build/m68k/mrm332/testsuites/samples/hello.bin`
  (`m68k-rtems6-objcopy -O binary`, 75328 bytes = 0x12640, loads at
  0x90000, so it spans 0x90000-0xa263f).
- Other samples beside it: base_sp, capture, minimum.norun, nsecs,
  paranoia, ticker, unlimited (`.exe`).
- RTEMS installed: `~/src/rtems/toolchain/m68k-rtems6/mrm332/`.
- Tools: `~/src/rtems/toolchain/bin/m68k-rtems6-*` (gcc, binutils, gdb,
  rtems-tools).

hello.exe layout:
- LOAD 0: .text VMA=LMA 0x90000, 0x1207c bytes.
- LOAD 1: .data/.bss/.noinit/.rtemsstack VMA 0x3000, LMA 0xa2080
  (`__data_start_rom`), file 0x5c0, mem 0x36d0.
- Entry `start` = 0x9000c; `RamEnd` = 0x80000.
- hello.bin starts `beef beef 0000 0000 0009 000c`: the CPU32Bug
  header, start pointer at 0x90008 = 0x9000c, as the plan's shim
  expects.

## Versions

- RSB tag 6.3, commit 10b4e2fa2358c884a086840e5a14f8ffafbb29d2
  (gitlab.rtems.org/rtems/tools/rtems-source-builder).  RSB reports
  itself "modified", but `git status` is clean.
- RTEMS tag 6.3, commit de23ff5960decc2db58e75188a0ca28f4c6864d8
  (gitlab.rtems.org/rtems/rtos/rtems).
- GCC 13.3.0 20240521, Newlib 1b3dcfd, rtems-tools adf3e254d08f.
  Multilib includes `mcpu32;@mcpu=cpu32`.
- Build set `6/rtems-m68k`, `--prefix=$HOME/src/rtems/toolchain --jobs=20`.
- RTEMS config: `./waf bspdefaults --rtems-bsps=m68k/mrm332` unchanged
  (BUILD_SAMPLES is already True by default), `./waf configure
  --prefix=$HOME/src/rtems/toolchain && ./waf && ./waf install`.

## Time and disk

- Toolchain: 26 min 39 s (RSB "Build Set: Time"), 20 cores.
- RTEMS configure+build+install: about 9 s.
- RSB-reported peak usage 9.8 GB (it cleans as it goes).
- Now: 3.0 GB total in `~/src/rtems`: prefix 2.4 GB, rtems tree with
  build 399 MB, RSB 188 MB (of which 168 MB are downloaded sources).
  211 GB still free.

## Build notes

Three compiler warnings in the BSP build, none fatal:
- `bsps/shared/irq/irq-generic.c:53`, `irq-record.c:56`:
  `-Warray-bounds` on `rtems_interrupt_entry *[0]`.
- `bsps/shared/start/setvec.c:59`: incompatible pointer type passed to
  `_CPU_ISR_install_raw_handler`.

## Logs

`~/src/rtems/logs/`: `rsb-m68k.out` (console), `rsb-m68k.log` (full
RSB log), `rtems-mrm332.log` (waf), `mrm332-defaults.ini`.

Not run in the emulator (waits for step 0).
