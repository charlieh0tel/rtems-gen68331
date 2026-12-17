# How the gen68331 BSP came about

November 2026.  Why the BSP starts from mrm332, what was wrong with
mrm332, and the choices made since.  `ISSUES.md` has every problem with
its fixing commit; `git -C rtems log 6.3..mc683xx` has the changes.

## RTEMS and CPU32

RTEMS 6 still has m68k BSPs for CPU32 parts, deprecated in 6 for
removal in 7
(<https://lists.rtems.org/pipermail/users/2024-October/069029.html>).
`main` keeps only ColdFire
(<https://docs.rtems.org/docs/main/user/bsps/bsps-m68k.html>); mrm332
went in February 2025
(<https://lists.rtems.org/pipermail/bugs/2025-February/042724.html>).

| BSP | Modules | How close to an MC68331 |
| --- | --- | --- |
| mrm332 (Mini RoboMind) | MC68332: SIM, QSM, TPU | The same for what it uses: the SIM and the QSM's SCI, never the TPU |
| gen68340 | 68340: SIM40, DUART-like serial, timers | The CPU32 core only |
| gen68360, pgh360 | QUICC: SIM60, CPM | The CPU32+ core only |

Hence mrm332.  It links its text at 0x90000 and its RAM at 0x3000, and
leaves the chip selects, the SCI's setup and the low vectors to a
monitor, CPU32Bug.

## The first runs

A hand-written program, then unmodified mrm332 samples, ran behind a
small boot shim that did CPU32Bug's work.  That showed:

- Out of reset CSBOOT answers for the first Mbyte (MC68331UM Table
  4-24), so a 512 Kbyte ROM shows at 0 and again at 0x80000.  Code
  running from the upper copy can move CSBOOT there and put RAM at 0.
- mrm332's `.data` copy depended on the RAM byte at address 1, and its
  `linkcmds` lost sections to `--gc-sections`, so that `_init` ran off
  its end: no sample of the stock 6.3 build could run as built.
- Its clock counted each 1.0986 ms PIT interrupt as 1 ms, and time had
  no resolution between ticks.
- Its polled output yielded the CPU between characters, so tasks' output
  was interleaved.

gen68331 is a copy of mrm332 with these fixed.  It needs no monitor or
shim, and mrm332 itself is unchanged.

## Choices

- **Halt on shutdown.**  `bsp_reset` halts the CPU with a double bus
  fault: it makes SP odd and pushes, and stacking the address error
  faults again (CPU32RM 6.3.1.4, 7.2.2.3).  It clears SYPCR's HME so the
  halt monitor does not reset the chip (MC68331UM 4.2.8, D.3.12).
  mc683xx-run ends there.  LPSTOP or STOP with interrupts masked would
  sleep until the runner's time limit, and BGND without background mode
  enabled is an illegal instruction.
- **RAM starts at 0x1000.**  The first 4 Kbyte stay unused, so nothing
  is at or near NULL.
- **The tick.**  10 ms is 81.92 PIT clocks at 32.768 kHz, so each period
  is 81 or 82 clocks: the first clock at or after the tick's true end.
  Ticks of a whole number of clocks (10.0098 ms) failed
  `sptimecounter02`, and jittered ticks that were exact only on average
  failed `sp69`.  The GPT's TCNT is the timecounter.
- **16.777216 MHz**, the MC68331's rating (MC68331UM Table A-4), not
  mrm332's 25.17 MHz.

## Tests

The first complete testsuite run had 468 PASS, 81 FAIL and 87 HANG.
That was 636 tests; excluding those that do not fit the board's memory
left 540, plus the harness's two receive tests.
`harness/results/results.md` has the latest run.

The 16 expected failures: seven IMFS rename and symlink tests and
`psxfenv01`, which RTEMS itself expects; `spfatal26`, since the m68k
port reports no CPU exception as a fatal source; and `stringto01`, since
libgcc's m68k `__truncdfsf2` ignores overflow
(`harness/repro/truncdfsf2.c`); `spintrcritical01` to `05`, too slow on
this board, and `spconsole01`, which needs 115200 baud (`ISSUES.md`, 15
and 18).

A polled console reads one character a tick, so faster input overruns
the SCI's single receive buffer; the harness feeds that test one
character every 20 ms.
