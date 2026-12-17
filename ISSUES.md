# gen68331 issues

RTEMS 6.3 (de23ff5960), branch `mc683xx` of
<https://github.com/charlieh0tel/rtems>, the submodule `rtems/`.
`bsps/m68k/gen68331` started as a verbatim copy of `bsps/m68k/mrm332`
(54013c4422); mrm332 stays stock.  Each entry: symptom, cause, fix.
Board: `harness/gen68331.toml` on mc683xx-run, 0.9.0 when these were
found and fixed.

## 1. `.data` not copied on a board with zeroed RAM

- Symptom: hello prints nothing; `INTERNAL_ERROR_TOO_LITTLE_WORKSPACE`,
  then printk through a NULL `BSP_output_char` jumps to 0.
- Cause: `bsp.h` declared the linker symbol `_copy_data_from_rom` (= 1)
  as `extern bool`, so `start_c` tested the byte at address 1 (`tstb 1`),
  nonzero on an MRM332 only because CPU32Bug's vectors sit there.
- Fix: e057f5a6cc, declare it `extern char[]` and test its address.

## 2. `_init` runs off its end under `--gc-sections`

- Symptom: vector 4 (illegal instruction) in `.rodata` right after
  `_init`; with KEEP on `.init` alone, `__do_global_ctors_aux` calls 0.
- Cause: RTEMS links with `-Wl,--gc-sections`; mrm332's linkcmds lists
  `.init`, `.fini`, `.ctors`, `.dtors` without `KEEP`, so crtn.o's
  epilogue and the ctor/dtor sentinels were dropped.
- Fix: 0db45a5aed, KEEP them and the init/fini arrays, `.eh_frame`,
  `.jcr` and the sysctl sets, as `bsps/m68k/shared/start/linkcmds.base`.

## 3. Needs CPU32Bug to start

- Symptom: no boot from reset; mrm332 starts from a `0xbeefbeef`
  header and expects the monitor to have set up chip selects, the SCI
  and a vector table at 0.
- Cause: the BSP leaves all of that to CPU32Bug.
- Fix: 80dd95a499, a vector table at ROM offset 0 (reset PC in the
  0x80000 copy), the start code turns the watchdog off and programs
  CSBOOT (ROM 512K at 0x80000) and CS0 (RAM 512K at 0); `start_c` sets
  up the SCI for printk and copies the ROM vector table to RAM; the
  spurious handler goes on every vector.  Links ROM at 0x80000, RAM at
  0x1000.

## 4. Shutdown spins forever

- Symptom: after `[ RTEMS shutdown ]` the CPU loops
  (`bspreset-loop.c`); mc683xx-run runs to `--seconds` and exits 0.
- Cause: no monitor to return to; `reboot()` was a CPU32Bug trap.
  mc683xx-run ends a run only at a halt (exit 3), background mode, a
  hook or a fault; STOP/LPSTOP sleep until `--seconds` (exit 0,
  `reason=budget`, checked), and BGND without BDM enabled is an
  illegal instruction (vector 4, checked).
- Fix: 6f05216573, `bsp_reset` halts the CPU in the double bus fault
  condition (odd SP, push: CPU32RM 6.3.1.4, 7.2.2.3) with the halt
  monitor left off in SYPCR (MC68331UM 4.2.8, D.3.12).  mc683xx-run then
  prints `reason=halted` and exits with status 3.

## 5. Clock 9.86 % slow, no sub-tick time, 25.17 MHz

- Symptom: ticker's 35 RTEMS seconds took 39.2 s; nsecs read identical
  pairs; the CPU ran above the MC68331's 16.78 MHz rating.
- Cause: each PIT interrupt (PITM 9: 1.0986 ms) counted as 1 ms; no
  timecounter; mrm332.h hard-coded SYNCR for 25.17 MHz.
- Fix: db515cc59a, one PIT interrupt a tick, its period 81 or 82 PIT
  clocks (error diffusion: ticks never early, exact on average); the
  GPT's TCNT is the timecounter; `GEN68331_SYSTEM_CLOCK_HZ` (default
  16777216) and `GEN68331_REFERENCE_CLOCK_HZ` (32768) BSP options pick
  SYNCR.  A first version (whole PIT clocks at or above the tick,
  10.0098 ms) failed sptimecounter02 (1 ms per s bound) and the
  spintrcritical tests; an exact-average version with up to 0.98 ms
  jitter failed sp69 (60 ticks measured 599.78 ms < 600).

## 6. printk yields the processor

- Symptom: tm and psxtm tests crash in `_Thread_Do_dispatch` with no
  executing thread during an init-time fatal error; sp tests fail with
  garbled, interleaved output and wrong task orders (sp05, sp12-14,
  sp16, sp57, sp62, psx05/06/08, rhealstone ...).
- Cause: `SciWriteCharWait` (printk's polled output) called
  `rtems_task_wake_after(RTEMS_YIELD_PROCESSOR)` while TDRE was clear.
- Fix: 69eef5f9cf, busy-wait.

## 7. Per-CPU data offsets misaligned

- Symptom: sppercpudata01 `off % CPU_HEAP_ALIGNMENT == 0`.
- Cause: linker sets sat inside `.text`/`.data` at the previous
  section's (2-byte) alignment, so a set's begin marker was less
  aligned than its items.
- Fix: 13919da019, ALIGN(16) before the roset and rwset.

## 8. Tests that exit with the console open never shut down

- Symptom: termios02, defaultconfig01, psxdevctl01 print END, then
  spin in `SciWriteCharWait` with SCCR1 = 0.
- Cause: `SCI_DISABLE_INT_ALL` was 0xFF00, clearing TE and RE as well
  as TIE/TCIE/RIE/ILIE (MC68331UM D.4.5), so closing the termios
  console turned the transmitter off.
- Fix: 23c6b12fb2, 0xFF0F.

## 9. Tests too big for a 512K/512K board, and expected failures

- Symptom: `region rom overflowed` (exit03, rcxx01);
  `INTERNAL_ERROR_TOO_LITTLE_WORKSPACE` (tm*, psxtm*: OPERATION_COUNT
  100); RAM disks that do not fit (mdosfs*, mrfs*, fsbdpart01,
  fsdosfsformat01, fsdosfssync01, fsrofs01, fsrfsbitmap01); validation
  suites; sp71 (65535 ports).
- Cause: board size; mrm332's test config linked only tstnoiconv.
- Fix: 0ff81c3715, link tstsmallmem and tstnorfs, exclude the DOSFS
  RAM-disk tests, and mark expected-fail: spfatal26 (the m68k port
  reports no CPU exception as RTEMS_FATAL_SOURCE_EXCEPTION) and
  stringto01 (toolchain: libgcc `config/m68k/fpgnulib.c`
  `__truncdfsf2` has no overflow/infinity case: `(float)` of inf gives
  1.0, of DBL_MAX 1.0, of 0x4812000000000000 0x80900000;
  `harness/repro/truncdfsf2.c`).

## 10. Header named for the old board

- Symptom: the gen68331 BSP installed `mrm332.h`.
- Fix: f91940a904, renamed `gen68331.h`; mrm332 keeps its own.

## 11. Console baud rate fixed at 9600

- Symptom: 9600 written into four places in `sci.c`; termios opened at
  B9600 regardless.
- Fix: 3325c387ad, BSP option `GEN68331_CONSOLE_BAUD` (default 9600),
  checked against SCBR's range (MC68331UM D.4.4), and termios's initial
  speed set to it at first open.  Checked at 38400: hello's banner
  takes 0.19 s of board time instead of 0.69 s; termios tests pass.

## 12. Interrupt-driven console reads end of file when input pauses

- Symptom: the SCI receive test (`harness/rx`) fed one byte per 20 ms
  got one partial line, then `fgets` returned NULL; with no input at
  all it ended at once.
- Cause: RTEMS cpukit, not the BSP.  Since "termios: Use
  self-contained objects" (2c12262f9a), a new tty is zero-filled with
  `rawInBufSemaphoreWait` false (the old `rawInBufSemaphoreOptions`
  zero meant RTEMS_WAIT); only `rtems_termios_ioctl()` sets it for
  ICANON.  So, until a tcsetattr(), `fillBufferQueue` tries the
  semaphore once and returns 0.  Confirmed by a tcgetattr/tcsetattr
  pair in the test, which made it pass.  Affects every interrupt-driven
  legacy termios console.
- Fix: 20ffaeb70b (cpukit/libcsupport/src/termios.c), set the
  canonical wait at open, as the ioctl does.
- Upstream: known as issue #3790 ("Terminal should block in default
  config case", open since 5.x), which proposes the same fix, unmerged
  as of main f6aeea9ed4; #5012 was closed with only the tcsetattr
  workaround.  Not filed or commented on.

## 13. No way to use the polled console

- Symptom: sci.c has polled termios callbacks, never selected.
- Fix: 3e95ef01d5, BSP option `GEN68331_CONSOLE_POLLED`.  Polled
  receive reads one character a tick (termios's
  `rtems_task_wake_after(1)` between polls) from the SCI's single
  receive buffer, so input faster than one character per tick overruns
  (checked at 2 ms per byte: most characters lost), and characters
  arriving while the console writes (busy-waiting) are lost too.  The
  test feeds the polled build one byte per 20 ms (`--turn 0.02`).

Issues 14 to 24 come from a review of 3e95ef01d5 against the manuals,
2026-12-16, not from failures: the emulator accepts byte writes to a
16-bit memory on one select, checks no access times, and always reads
SLOCK as 1.  UM is MC68331UM.

## 14. Byte writes to RAM spoil the other byte of the word

- Symptom: none on the emulator; on hardware, memory corruption.
- Cause: one select, CS0, covered the 16-bit RAM.  The MCU drives a byte
  onto both halves of the bus, so each byte needs its own select (SIMRM
  5.5.2, 5.5.3, 5.7.2; 7.11.1 is Motorola's example).
- Fix: c32b242696, CS0 selects the upper byte, CS1 the lower.

## 15. ROM and RAM use fast termination

- Symptom: none on the emulator.  At 16.78 MHz it left 29.6 ns from chip
  select and 55.4 ns from address (UM Table A-6, note 15).
- Fix: 86d7fe9015, BSP options `GEN68331_ROM_WAIT_STATES` (1) and
  `GEN68331_RAM_WAIT_STATES` (0).  The BSP's README has the times.
- Cost: the CPU is up to 1.5 times slower.  spintrcritical01 to 05 now
  fail and are marked so: with 1 ms ticks T_interrupt_test() needs more
  than 1/8 tick between iterations, so each takes two ticks, whose
  semaphore releases add up until the task never blocks (7625 after
  10000 iterations).  With 2 ms ticks they pass.

## 16. A receive overrun can wedge the SCI

- Cause: the driver tested only RDRF, and reading SCDR clears only the
  flags the last SCSR read saw (UM D.4.6; QSMRM 5.2.3), so an overrun
  between the two reads left OR set with RDRF clear.  The manuals
  disagree on whether OR alone interrupts and blocks reception (UM
  D.4.5, 6-29; QSMRM 5-8, 5-11, 5-20).  Inherited.
- Fix: 7b6362d6fb, decide on one SCSR read, and read SCDR for OR too.
  Checked by forcing that state: the driver clears it and input goes on.

## 17. tcsetattr() and the last close change SCCR1 with interrupts on

- Cause: the SCI's interrupt changes SCCR1 too.  TIE could come back
  after the transmitter finished, which garbled output, and a request
  withdrawn before its acknowledge may be spurious (CPU32RM 6.2.11;
  SIMRM 6.4.3), which is fatal here.  Inherited.
- Fix: 51ba6aa343, both hold termios's device lock.  The same commit
  makes console output wait for room in the transmitter after a printk,
  where it dropped a character.

## 18. Baud rates with large errors are accepted

- Symptom: 115200 baud is 9 % slow at 16.78 MHz (UM 6.4.3.3).  A
  `GEN68331_CONSOLE_BAUD` unknown to termios left it with B0.
- Fix: 2abfe270ab, a termios device driver, since termios discards what the
  legacy callbacks return; then a2290284b6, more than 3 % off is an error
  from tcsetattr(), and from the compiler for the console's rate.  3 %
  is this BSP's choice; the manuals give no tolerance.
- Cost: spconsole01 needs 115200 baud, so it fails and is marked so.  It
  passed before only because the emulator accepts the 9 % error.
- Left: termios stores the new attributes before it asks the driver, so
  after a refusal tcgetattr() returns the refused ones.

## 19. Parity and 7-bit characters use the wrong SCCR1 modes

- Symptom: 8 bits and parity sent 7 and parity; 7 bits sent 9.
- Cause: the parity bit takes a data bit's place (UM Table 6-6).
  Inherited.
- Fix: 66491e61b7.  tcsetattr() refuses 5 and 6 bits, and 7 without
  parity, which the SCI does not have.  It ignores CSTOPB.

## 20. Some tick lengths are wrong

- Symptom: from 31.1 to 62.5 ms every tick was 62.5 ms; longer ones were
  up to 62.5 ms late; at 1 s uptime stood still; under 122 us ticks were
  122 us.
- Cause: the PIT's prescaler has a 62.5 ms clock, and TCNT wraps in 1 s.
- Fix: 4e3b3accce, a long tick is several unprescaled periods, and a
  length the timers cannot do, under 123 us or over 888 ms by default,
  is a fatal error at start.  Checked from 500 us to 888 ms.  200 us
  and less take the whole CPU.

## 21. start_c trusts SLOCK right after changing W and Y

- Cause: no manual says how soon SLOCK falls.  The default clock does
  not change W or Y.  Inherited.
- Fix: 744b713268, leave them alone if right, else wait the longest lock
  time, 20 ms (UM Table A-4).  Not exercised: the emulator is always
  locked.

## 22. The clock options accept frequencies beyond the ratings

- Fix: dc0afbe77c, compile-time errors outside 25 to 50 kHz and 131 kHz to
  20.97 MHz (UM Tables A-4, A-4a).

## 23. The baud rate and frame change during a transfer

- Cause: SCCR0 and SCCR1 were rewritten at any time, which can disrupt a
  transfer (UM D.4.4, D.4.5) and garble the last characters.  Inherited.
- Fix: 14d11389a8, wait for the transmitter to finish, and write only what
  changes.  A character being received may still be lost.

## 24. Ports E and F are outputs driven low

- Symptom: AS, DS and SIZ are not available to the board, and pins that
  may be inputs are driven (UM 4.9).  Inherited.
- Fix: f80608db2e, they keep their reset values.

## 25. QSMCR's STOP bit after reset

- The MC68331 manual says that STOP is set during reset and that its
  reset value is 0 (UM D.4.1).  With STOP set the SCI does not run.
- Fix: 33d244fb41, write QSMCR before the first use of the SCI.

## RAM starts at 0x1000

Kept: linkcmds leaves the RAM's first 4 Kbytes unused so that no object
sits at or near a null pointer (a stray NULL dereference reads unused
RAM instead of live data, and no object's address compares equal to
NULL).  The comment is in `bsps/m68k/gen68331/start/linkcmds`.

## Open

Nothing known.  The BSP has not run on a real MC68331.

Whetstone (BENCHMARK, soft-float double) passes but needs 16437 s of
board time at 16.78 MHz; run-tests.py gives it a 40000 s budget.
