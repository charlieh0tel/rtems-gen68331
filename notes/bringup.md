# RTEMS "hello" on mc683xx: exploratory research

2026-11-23.  Read-only: nothing was cloned, downloaded, built or
installed, and no repo file was changed.  The mrm332 BSP sources were
fetched read-only into the session scratchpad to read them
(`.../scratchpad/rtems-mrm332/`, from
`https://raw.githubusercontent.com/RTEMS/rtems/6/bsps/m68k/mrm332/...`).

Bottom line: **the mrm332 BSP (68332, RTEMS 6.x) uses only the SIM
(PIT, SYNCR, SYPCR) and the QSM's SCI.  It uses no TPU.  So it is
software-identical to an MC68331 for what it touches.**  An unmodified
mrm332 `hello.exe` should run on a minimal board file (one ROM, one
RAM, the SCI on `external.console`), plus a ~20-instruction boot shim
that takes the place of the CPU32Bug monitor the BSP assumes.  I
expect no emulator change.  What is missing is an `m68k-rtems6`
toolchain: the installed `m68k-linux-gnu-gcc` cannot build RTEMS.

## 1. RTEMS m68k status and the CPU32 BSPs

Releases: 6.1 (2025-01-22), 6.2 (2025-12-19), 6.3 (2026-11-01)
(https://ftp.rtems.org/pub/rtems/releases/6/,
https://rtems.org/news/2025-01-22-rtems-6-1-released).

- The `6` branch (all 6.x) still has `bsps/m68k/{av5282, csb360,
  gen68340, gen68360, genmcf548x, mcf5206elite, mcf52235, mcf5225x,
  mcf5235, mcf5329, mrm332, mvme147, mvme147s, mvme162, mvme167,
  uC5282}`.  I listed these with the GitHub mirror API (`contents/bsps/m68k?ref=6`).
- `main` (future 7) keeps only ColdFire: `av5282, genmcf548x,
  mcf5235, mcf5329, uC5282`
  (https://docs.rtems.org/docs/main/user/bsps/bsps-m68k.html).
- The project deprecated mrm332, gen68340, gen68360(_040), pgh360,
  csb360, mvme147/162/167 and others in 6, for removal in 7
  (https://lists.rtems.org/pipermail/users/2024-October/069029.html).
  They were removed on main in Feb 2025: mrm332 in MR !399
  (https://lists.rtems.org/pipermail/bugs/2025-February/042724.html),
  gen68340 in !392
  (https://lists.rtems.org/pipermail/bugs/2025-February/042709.html),
  mvme162 in !396.  The tracking issue is #5031.  The RSB/rtems-tools
  test configs dropped them too (Tools !50).
- 6.1 obsoleted the 68302 BSPs, gen68302 and ods68302 (6.1-rc1 release
  notes).  Those were 68000-core parts, not CPU32.

| BSP | Last in | CPU / modules | Console | Clock tick | Memory map / boot | Closeness to MC68331 |
| --- | --- | --- | --- | --- | --- | --- |
| **mrm332** (Robominds Mini RoboMind) | 6.x (6.3); gone in 7 | MC68332: SIM, QSM, TPU | QSM SCI: printk polled (`BSP_output_char = SCI_output_char`); termios interrupt-driven, QIVR 68, QILR level 6, 9600 8N1 default (`console/sci.c` l.229-271, 554-571) | SIM PIT: PICR level 4 (`ISRL_PIT`), vector 64 (`MRM_PIV`), PITR PITM=9, about 1.098 ms from the 32.768 kHz reference; the ISR counts PIT ticks into ms (`clock/ckinit.c`, `start/start_c.c`) | `linkcmds`: ROM (text) `0x90000` len `0x70000`; RAM `0x3000` len `0x7d000` (to `0x80000`), work area to RamEnd.  SYNCR W=1 X=1 Y=0x17, 25.166 MHz from a 32768 Hz crystal (alternatives in `mrm332.h`: Y=0x0f, 16.777 MHz).  **Does not program any chip select**: it expects CPU32Bug to have done so, and starts at the address in a `0xbeefbeef, 0, start` header (`start/start.S`).  VBR=0 at entry (the monitor's vectors), then it copies vectors 4, 9, 31, 47, 66 into its own table in RAM. | **Exact for what it uses**: same SIM and QSM.  No TPU use anywhere (`grep -i tpu` empty).  The 68331's GPT is simply unused.  `btimer` is a stub. |
| efi332 (68332 hobby board; mrm332 was ported from it) | removed long before 6 (4.x era, exact release not found) | 68332 | SCI | PIT | -- | Same family as mrm332; not worth chasing. |
| **gen68340** (generic 68340/68349) | 6.x; gone in 7 | CPU32 core, but the 68340's SIM40 (MBAR-relocated), its own serial module (DUART-like, `m340uart.c`) and timer modules; no QSM | 68340 serial module | 68340 PIT (`SIMPITR`) | Its `init68340.c` programs the SIM40 | **Poor**: CPU32 core only; the module register maps differ. |
| **gen68360 / gen68360_040 / pgh360** (QUICC) | 6.x; gone in 7 | CPU32+ (or 68040 + QUICC), SIM60, CPM | CPM SMC/SCC | SIM60 PIT (`clock/clock.c`) | `init68360.c`, MBAR | **Poor**: the CPM has nothing like the QSM. |

The ColdFire BSPs and the mvme* ones (68030/68040) are not CPU32.

## 2. Toolchain on this machine

Searched PATH, `/opt`, `~/.local`, `~/src` and `/usr/bin`.  I also
ran `find / -xdev` for `m68k-rtems*` and `m68k-elf-gcc` and for a
newlib `libc.a`.

- **Present: `m68k-linux-gnu-gcc` 15.2.0** (Ubuntu
  `gcc-15-m68k-linux-gnu 15.2.0-16ubuntu1cross2`) and binutils 2.46,
  in `/usr/bin`.  `-mcpu=cpu32` is accepted.  It was built with
  `--disable-multilib` (`-print-multi-lib` gives only `.;`), and its
  one `libgcc.a` is a 68020+68881 build.  The C library is glibc
  (`libc6-dev-m68k-cross`); **there is no newlib**.  This is what
  `examples/firmware/demo/Makefile` uses, freestanding with no
  libgcc.
- **A CPU32 libgcc** exists:
  `/home/ch/src/smartclock/target/firmware/libgcc-cpu32/libgcc.a`
  (and copies under `smartclock/target/claude-scratch/...`).
  smartclock's `tools/firmware/cpu32_libgcc.py` built it from
  `gcc-15.2.0` source with the m68k-linux-gnu gcc and `-mcpu=cpu32`
  (soft float).  This is the libgcc behind `.claude/saved/cpu32-libgcc/*.elf`.
  Its `link.sh` points into a smartclockmon worktree; I did not go
  there.
- `qemu-system-m68k` is in `/usr/bin` (not relevant: it has no CPU32
  board).
- **Absent:** `m68k-rtems*`, `m68k-elf-*`, any RTEMS install
  (`/opt/rtems*`, `~/rtems*`), and m68k newlib.
- **pForth was not built by anyone.**  It is the HP firmware's own
  console language, reached on real units with
  `:SYSTem:LANGuage "PFORTH"`
  (`smartclock/docs/sessions/58503a-3704-pforth.txt` header,
  `docs/sessions/README.md`).  It needed no toolchain.

**Why the installed gcc cannot build RTEMS:** RTEMS needs a
`m68k-rtems6` GCC.  That compiler has newlib configured for RTEMS
(`__rtems__`, `sys/lock.h`, RTEMS crt and specs) and a multilib set
that includes cpu32.  Building the kernel with a linux-gnu compiler
is unsupported: there are no newlib headers and the wrong target
macros.  The CPU32 libgcc above helps only bare-metal C.

**Getting one (needs approval; nothing done):**

1. Download the RSB release tarball for 6.3 from
   `https://ftp.rtems.org/pub/rtems/releases/6/6.3/` into `~/src`
   (or clone `rtems-source-builder` at tag 6.3).  It fetches its own
   sources during the build, about 380 MB of tarballs.
2. `cd ~/src/rtems-source-builder-6.3/rtems && ../source-builder/sb-check`
3. `../source-builder/sb-set-builder --prefix=$HOME/src/rtems/toolchain 6/rtems-m68k`
   builds binutils, gcc+newlib, gdb and rtems-tools for
   `m68k-rtems6`.  Sizes from the 6.1-rc1 m68k build report
   (https://lists.rtems.org/pipermail/build/2024-January/050489.html):
   about 10 GB peak build space (gcc+newlib 7.7 GB alone), 2.2 GB
   installed, about 31 minutes on that host.  That report's build
   failed later fetching rtems-tools from a moved URL; a release
   tarball should not hit that.  Use `--prefix` under `~/src`, never
   on PATH.  Call it by full path or a per-shell `PATH=...`.
4. RTEMS kernel for the BSP, either from the 6.3 `rtems-6.3.tar.xz`
   or by RSB (`--with-rtems-bsp=m68k/mrm332 6/rtems-kernel`).  With
   waf:
   `./waf bspdefaults --rtems-bsps=m68k/mrm332 > config.ini`, set
   `BUILD_SAMPLES = True`, then
   `./waf configure --prefix=$HOME/src/rtems/toolchain && ./waf && ./waf install`.
   The result is `build/m68k/mrm332/testsuites/samples/hello.exe`.
   It takes minutes and a few hundred MB.
   Risk: the project marked mrm332 obsolete and no longer tests it,
   so a 6.3 build of it may have bit-rotted.  Use 6.1 if 6.3 fails.

## 3. Gap list

| Item | Kind | Notes |
| --- | --- | --- |
| A TPU | none | mrm332 does not touch the TPU.  The 68331 has the GPT there; RTEMS leaves it alone. |
| SIM: SYNCR, SYPCR, PIT, ports E/F, SIMCR | emulator: present | All modeled (README Status).  25.17 MHz is accepted: the emulator only bounds the reference (`crates/mc683xx/src/sim/clock.rs:60`). |
| SCI polled + RX/TX interrupts at QILR/QIVR | emulator: present | The echo and demo boards exercise the SCI and its interrupts. |
| Chip selects programmed before RTEMS's `start` | **board file + boot shim** | The BSP leaves this to CPU32Bug.  The shim in the ROM's first bytes does it (below).  No BSP change. |
| Getting the ELF into the board | board file/tooling | The runner takes images, not ELF.  `objcopy -O binary` the shim and `hello.exe`, then concatenate at offset 0x10000.  Alternatively `--gdb`, then gdb `load`. |
| VBR=0 vectors 4/9/31/47/66 copied from RAM | none | They are copied from RAM at 0: garbage pointers, used only if a breakpoint, trace, NMI or vector 66 fires. |
| `btimer` (tmtests) | BSP | A stub.  Irrelevant for hello. |
| 64 KB RAM (58503A) vs 512 KB the BSP links for | board choice | Give the board 512 KB at 0.  The emulator does not care what the real 58503A fits. |
| 16.78 MHz (58503A SYNCR 0xcf80) vs 25.17 MHz | optional BSP change | One `#if` in `mrm332.h` selects Y=0x0f.  Not needed: SCI baud comes from `SYS_CLOCK`, so it stays consistent. |
| Relink at the 58503A map (ROM 0, RAM 0x100000) | BSP change | Needs a custom `linkcmds` and a vector table/start (`start.S` has none).  Avoid. |

Expected emulator changes: **none known**.  Trying it may surface
CPU32 core or SCI-interrupt bugs.  RTEMS's termios is interrupt-driven
TX, which mc683xx tests have used less.

## 4. The 58503A as template; the proposed minimal board

Current 58503A board file: the newest copy is
`/home/ch/src/smartclock/.claude/worktrees/agent-a14bdaad3f6724435/boards/58503a.toml`
(2026-11-17).  Older copies are under `.claude/counters/boards/`,
`.claude/mc683xx-port/boards/` and other worktrees.
**`.claude/worktrees/trunk-ref` is gone**, and smartclock's trunk
(`c6770134`) has no `boards/` dir.

What it has (read):
- `[chip] reference_hz = 32768`; SYNCR 0xcf80 = 16.777 MHz.
- `flash_low` 256 KB at 0 on CSBOOT (read) and CS6 (write).
- `flash_high` 256 KB at 0x40000 on CS1/CS7.
- `ram` 64 KB at 0x100000 on CS0 (read), CS2 (upper) and CS3 (lower).
- A DUART, CS5 decoder, latch, switch, FPGA, EEPROM, unconnected CS4,
  six QSPI peripherals and analog/GPS models.
- **No SCI net**: 3704's consoles are DUART channels
  (`smartclock/docs/firmware/58503a-3704.md`, "Serial", "The SCI
  driver").

Keep / drop / change:
- **Keep:** `type = "mc68331"`, `reference_hz = 32768` (MRM332 also
  uses a 32.768 kHz crystal; the BSP's PIT math assumes it).  Keep
  CSBOOT for the boot ROM, CS0 for RAM, and default `data`.
- **Drop:** all peripherals, the decoder, `[[unconnected]] CS4`, the
  QSPI devices and nets.  Drop flash write selects CS6/CS7, the
  second flash bank CS1, and the RAM byte-lane selects CS2/CS3.  RTEMS
  never writes flash, and one 16-bit RAM on CS0 with BYTE=both
  handles byte writes.
- **Change:** ROM is one 512 KB memory on CSBOOT, at 0x80000 after
  the shim moves it.  RAM is 512 KB at 0 on CS0, not 64 KB at
  0x100000, because the unmodified BSP links RAM 0x3000-0x80000 and
  text at 0x90000.  Add the SCI nets to `external.console`.

```toml
# A minimal MC68331 board for RTEMS's m68k/mrm332 BSP: the MRM332's
# map (RAM 0-0x7ffff, flash 0x80000-0xfffff with RTEMS at 0x90000),
# a 32.768 kHz reference, the SCI on a console.  rtems.bin: the boot
# shim at offset 0, hello.exe's binary at offset 0x10000.
version = 1

[board]
name = "rtems"
title = "A minimal MC68331 board for RTEMS (mrm332 BSP): ROM, RAM, the SCI"
images = ["rtems.bin"]

[chip]
type = "mc68331"
reference_hz = 32768

[[memory]]
name = "rom"
image = "rtems.bin"
size = 0x80000
fill = 0xff
attach = [{ select = "CSBOOT", role = "read" }]

[[memory]]
name = "ram"
size = 0x80000
writable = true
attach = [{ select = "CS0" }]

[[net]]
name = "console-out"
type = "serial"
from = "chip.TXD"
to = ["external.console"]

[[net]]
name = "console-in"
type = "serial"
from = "external.console"
to = ["chip.RXD"]
```

Not validated: writing it was out of scope.  It uses only keys from
`docs/board-files.md`.

**The boot shim (stands in for CPU32Bug), at ROM offset 0:**
- Out of reset, CSBOOT decodes the first MB (MC68331UM Table 4-24).
  A 512 KB ROM repeats in a larger block (`docs/board-files.md`,
  memory), so the ROM shows at both 0 and 0x80000.
- Vector 0 holds any SSP.  Vector 1 holds the PC
  `0x80000 + shim_offset`, the upper mirror.
- The shim:
  1. Writes SYPCR with the watchdog off.
  2. Sets CSBARBT = base 0x80000, block 512 KB (BLKSZ code 6,
     MC68331UM Table D-11), and CSORBT = both bytes, read, fast,
     supervisor/user.  It keeps running, because its addresses are in
     0x80000+.
  3. Sets CSBAR0 = base 0, 512 KB, and CSOR0 = both bytes, read/write,
     fast, S/U.  Sets CSPAR0's CS0 field to 16-bit, as
     `examples/firmware/demo/crt0.S` does.
  4. Loads the long at 0x90008 (the `start` pointer in mrm332's
     `0xbeefbeef` header) and `jmp`s there.
- RTEMS then sets VBR=0, its SP, SIMCR, SYNCR, PIT and ports itself
  (`start.S`, `start_c.c`).
- The installed `m68k-linux-gnu-as` assembles it today, with no new
  toolchain.

Image: `m68k-rtems6-objcopy -O binary hello.exe hello.bin`.
`rtems.bin` = shim padded to 0x10000, then `hello.bin`.  `hello.exe`'s
LMA starts at 0x90000 (text, then .data at `__data_start_rom`).  Then:

```
cargo run --release -p mc683xx-run -- rtems.toml --bind console=stdio --seconds 5
```

Output should be `*** BEGIN OF TEST HELLO WORLD ***`, `Hello World`
and the end banner, on the SCI at 9600.  The runner does not check
baud.

Should it live in mc683xx?  Yes, as `examples/boards/rtems.toml` plus
the shim source (an `.S`), alongside the demo board.  The image would
come from a `make rtems-image` that needs `m68k-rtems6` (like
`demo-image` needs m68k-linux-gnu-gcc), not part of `ci`.  An
`examples/tests` case would run it only when the image is present.
Whether to commit `rtems.bin` itself is the owner's call.

## 5. Recommended path, smallest first

0. **No approval needed beyond "build":** assemble the shim plus a
   20-line polled SCI "hello" in assembly, using the installed
   m68k-linux-gnu toolchain, into a scratch dir.  Run it on the board
   above.  This proves the map, the CSBOOT mirror trick, the chip
   selects and the console path before any RTEMS work.
1. **Approval: download and build the RSB `6/rtems-m68k` toolchain**
   (6.3 tarball, about 380 MB fetched, about 10 GB peak and 2.2 GB
   installed, about 30-60 minutes) into `~/src/rtems/toolchain`, off PATH.
2. **Approval: download and build RTEMS 6.3** (or 6.1) for
   `m68k/mrm332` with `BUILD_SAMPLES=True` (minutes, a few hundred
   MB).
3. Pack `rtems.bin` (shim + `hello.bin`) and run under
   `mc683xx-run --bind console=stdio`.  Then try `ticker` (PIT tick)
   and a sample that reads stdin (SCI RX interrupts).
4. Optionally (owner's choice) add `examples/boards/rtems.toml` and
   the shim to mc683xx, with a gated test.
5. Optionally (BSP change): a 16.78 MHz `mrm332.h` variant, or a
   58503A-map `linkcmds`, only if wanted.

## Questions for the owner

1. OK to fetch the RSB 6.3 tarball and build `6/rtems-m68k` into
   `~/src/rtems/toolchain` (about 10 GB peak disk, about 30-60 minutes)?
2. OK to fetch and build RTEMS 6.3 for `m68k/mrm332` (fall back to
   6.1 if 6.3's mrm332 no longer builds)?
3. Accept the MRM332 map (RAM at 0, ROM at 0x80000) over the 58503A's
   (ROM at 0, RAM at 0x100000)?  Using the MRM332 map keeps the BSP
   unmodified; using the 58503A map means a custom linker script and
   start code.
4. Step 0 (bare-metal shim + hello with the installed
   m68k-linux-gnu-as) first: OK?
5. Should `examples/boards/rtems.toml` and the shim go into mc683xx,
   and should the RTEMS image be committed or only built by a make
   target?
6. 25.17 MHz (BSP default) or 16.78 MHz (as the 58503A and the 16 MHz
   68331 run)?  The latter is a one-line BSP change.

## Step 0 results

2026-11-23.  Done, first try, no emulator change.  Files in
`.claude/scratch/rtems/step0/`: `step0.toml` (the section 4 board,
image renamed `step0.bin`), `shim.S`, `hello.S`, `regs.h`, `Makefile`
(`make` with `/usr/bin/m68k-linux-gnu-gcc -mcpu=cpu32 -nostdlib`).
Emulator: `cargo build --release -p mc683xx-run` at release-0.9.0
(addb0bc), `target/release/mc683xx-run`.

- Shim (linked at 0x80000, vectors SSP=0x80000, PC=0x80008): SYPCR =
  HME|BME; CSBARBT 0x0806, CSORBT 0x6bb0 (both, read, fast, S/U);
  CSBAR0 0x0006, CSOR0 0x7bb0 (both, R/W, fast, S/U); CSPAR0 |= CS0
  16-bit; checks 0xbeefbeef at 0x90000; `jmp` via 0x90008.
- hello at 0x90000 with the `0xbeefbeef, 0, start` header: VBR=0,
  SP=0x80000, SYNCR as start_c.c (W=1 Y=0x17, wait SLOCK, then X=1),
  SCCR0 = 82 (mrm332 SciSetBaud for 9600 at 25165824 Hz), SCCR1 TE|RE,
  polled TDRE/SCDR, waits TC; then writes/reads a long at RAM 0.

```
cd .claude/scratch/rtems/step0
/home/ch/src/mc683xx/target/release/mc683xx-run step0.toml --bind console=stdio --seconds 1 </dev/null
hello
ram ok
mc68331: stopped cycle=25165160 instructions=3135152 reason=budget
```

Exit 0; `--trace exceptions` shows none.  The cycle count confirms
25.17 MHz.  At `--seconds 0.01` output stops after "hello\r\nram", 10
frames, about 9600 baud: the SCBR is honored.

Confirmed: CSBOOT's 1 MB reset block mirrors the 512 KB ROM at 0x80000
(MC68331UM Table 4-24; board-files.md "A select's block larger than
the memory repeats it"); moving CSBARBT while running from the upper
copy works; CS0 RAM at 0 works.

Plan corrections / RTEMS-step notes:
- CPU32Bug also left the SCI enabled (TE/RE, baud).  mrm332 enables TE
  only in SciInterruptOpen (sci.c); printk (`SCI_output_char`, polled)
  before the console opens, e.g. a fatal error during init, would go
  nowhere.  The RTEMS shim should set SCCR0 = 82 and SCCR1 = TE|RE
  before jumping (baud from the final 25.17 MHz clock, though the
  emulator does not care).
- RTEMS's start.S writes SIMCR (FRZSW, MM, IARB) and start_c.c writes
  PICR/PITR, ports C/E/F and DDRE/DDRF; step 0 did not exercise those.
- 25.17 MHz is above the MC68331's rated 16.78 MHz (MC68331UM A, Table
  A-4); the emulator accepts it.  Fine for emulation.
- hello.exe's ELF LMA should be checked (`objdump -h`) to start at
  0x90000 with .data after text, so `objcopy -O binary` puts the header
  at file offset 0; pad the shim to 0x10000 as the Makefile does.

## Step 3 results

2026-11-23.  **hello, ticker, nsecs, base_sp and unlimited all run to
`[ RTEMS shutdown ]` on mc683xx-run at release-0.9.0 (addb0bc), with
no emulator change.**  Two mrm332 BSP bugs had to be worked around,
both outside RTEMS's tree: one in the shim (CPU32Bug-like RAM at 0),
one by relinking the samples in scratch with a copy of the BSP's
linkcmds plus `KEEP`.  No emulator bug or gap found.

Files: `.claude/scratch/rtems/hello/`: `mrm332.toml` (the step 0
board, image `hello.rom`), `shim.S`, `regs.h`, `Makefile`,
`relink/linkcmds` (+ `linkcmds.orig`, the maps), `*.out` (console
captures).  Nothing in `~/src/rtems` or the mc683xx tracked tree was
changed.

### Start-code assumptions checked (bsps/m68k/mrm332/start/)

- `start.S`: masks interrupts, VBR=0 ("CPU32Bug vector table"), SP =
  `_ISR_Stack_area_end` (0x66d0, in RAM, so CS0 must already be set),
  SIMCR, then `jsr start_c`.  No chip selects: the monitor's job.
- `start_c.c`: SYNCR (W=1 Y=0x17, SLOCK, X=1, EDIV), SYPCR, PICR/PITR,
  ports C/E/F; **the .data copy from ROM is in start_c** (`_etext` =
  0xa2080 -> `_copy_start` = 0x3000 .. `_edata` 0x35c0), guarded by
  `if (_copy_data_from_rom)`; clears .bss; copies vectors 4, 9, 31,
  47, 66 from the monitor's table at VBR=0 into `M68Kvec`; VBR =
  `M68Kvec`.
- `console/sci.c`: printk is `SCI_output_char` -> `SciPolledWrite`,
  polled, with no setup of its own (TE only in `SciInterruptOpen`), so
  the shim leaves SCCR0 = 82, SCCR1 = TE|RE.  The interrupt-driven
  termios path (QIVR 68, QILR level 6) is never written to by these
  samples: their output goes through the test printer -> `rtems_putc`
  -> printk.  So **SCI interrupts were not exercised** (no vector 68 in
  any trace).
- `objdump -h hello.exe`: .text VMA=LMA 0x90000 size 0x1207c, .data
  VMA 0x3000 LMA 0xa2080 size 0x5c0; `objcopy -O binary` gives the
  header at file offset 0 and .data right after text (0x12080).

### Shim changes over step 0

- SCCR0 = 82 (9600 at 25165824 Hz), SCCR1 = TE|RE before the jump.
- A RAM vector table at 0, as CPU32Bug's: vector 0 = 0x00080000, the
  other 255 -> `unexpected` (`stop #0x2700`).  This makes the byte at
  address 1 nonzero (0x08): see problem 1.

### Commands

```
cd /home/ch/src/mc683xx/.claude/scratch/rtems/hello
make            # <sample>.rom: shim + the build's unmodified <sample>.exe
make keep       # <sample>.keep.rom: shim + relink/<sample>.exe (KEEP linkcmds)
R=/home/ch/src/mc683xx/target/release/mc683xx-run
$R mrm332.toml --bind console=stdio --seconds 3 </dev/null                          # hello.rom: no output
$R mrm332.toml --firmware hello.keep.rom --bind console=stdio --seconds 3 </dev/null
$R mrm332.toml --firmware ticker.keep.rom --bind console=stdio --seconds 40 </dev/null
$R mrm332.toml --firmware nsecs.keep.rom  --bind console=file:nsecs.out --seconds 30 </dev/null
```

The relink (Makefile `relink/%.exe`) reproduces the samples' waf link
(c4che `LDFLAGS`: `-qrtems -mcpu=cpu32 -Wl,--gc-sections`, the samples
group's `-Wl,--wrap=printf/puts/putchar`, `-lrtemstest`) with
`-Lrelink` first so `relink/linkcmds` wins.  Same section sizes as the
build's hello.exe; function order differs (library order).

Debugging used `--trace exceptions`, `--watch-code`, `--position` and
`--gdb 127.0.0.1:34567` with `~/src/rtems/toolchain/bin/m68k-rtems6-gdb -batch`
(hbreak on `boot_card`, `bsp_fatal_extension`; `bt`).

### Console output

hello (`hello.keep.rom`; shutdown banner by 0.5 s of board time;
exit status 0 at the `--seconds` budget):

```


*** BEGIN OF TEST HELLO WORLD ***
*** TEST VERSION: 6.0.0.de23ff5960decc2db58e75188a0ca28f4c6864d8
*** TEST STATE: EXPECTED_PASS
*** TEST BUILD:
*** TEST TOOLS: 13.3.0 20240521 (RTEMS 6, RSB 10b4e2fa2358c884a086840e5a14f8ffafbb29d2-modified, Newlib 1b3dcfd)
Hello World

*** END OF TEST HELLO WORLD ***


[ RTEMS shutdown ]
RTEMS version: 6.0.0.de23ff5960decc2db58e75188a0ca28f4c6864d8
RTEMS tools: 13.3.0 20240521 (RTEMS 6, RSB 10b4e2fa2358c884a086840e5a14f8ffafbb29d2-modified, Newlib 1b3dcfd)
executing thread ID: 0x0a010001
executing thread name: UI1 
mc68331: stopped cycle=75486949 instructions=9307356 reason=budget
```

"Exit cleanly": after shutdown the BSP's `bsp_reset` is
`bsps/shared/start/bspreset-loop.c`, an endless loop (pc 0x97d88,
SR 0x2700, `--position`).  The runner has no way to see that as an
end, so the run lasts `--seconds` and exits 0.  No exceptions traced.

ticker (`ticker.keep.rom`, `--seconds 40`; END appears between 39 and
39.5 s of board time):

```
*** BEGIN OF TEST CLOCK TICK ***
(version/state/build/tools lines as hello)
TTTA2  - rteA1  - rtemA3  - rtemms_clock_ges_clock_ges_clock_get_tod - t_t_tod - 09:09:00:tod 00:00   - 12/09:00   00:12/31/031/1988
01988
   12/31/1988
TA1  - rtems_clock_get_tod - 09:00:05   12/31/1988
TA2  - rtems_clock_get_tod - 09:00:10   12/31/1988
TA1  - rtems_clock_get_tod - 09:00:10   12/31/1988
TA3  - rtems_clock_get_tod - 09:00:15   12/31/1988
TA1  - rtems_clock_get_tod - 09:00:15   12/31/1988
TA2  - rtems_clock_get_tod - 09:00:20   12/31/1988
TA1  - rtems_clock_get_tod - 09:00:20   12/31/1988
TA1  - rtems_clock_get_tod - 09:00:25   12/31/1988
TA3  - rtems_clock_get_tod - 09:00:30   12/TA2  - 31/rtems_cl1988
ock_get_tod - 09:00:30   12/31/1988
TA1  - rtems_clock_get_tod - 09:00:30   12/31/1988

*** END OF TEST CLOCK TICK ***


[ RTEMS shutdown ]
...
executing thread name: TA1 
```

PIT: only vector 64 (MRM_PIV) in the trace, level 4, every 27648
clocks = 36 / 32768 s = 1.0986 ms at 25165824 Hz (PITR PITM=9, no
prescale: MC68331UM 4.2.11, period = 4 x PITM / fref).
That is what the BSP programs.  The interleaved lines are expected,
not a bug: `SciWriteCharWait` (sci.c:1382) calls
`rtems_task_wake_after(RTEMS_YIELD_PROCESSOR)` while TDRE/TC is clear,
so the three equal-priority tasks that wake on the same tick take
turns a character at a time.

Also run: nsecs (to END; sub-tick nanoseconds read 0, see problem 4),
base_sp (to END), unlimited (TEST1-3 to END).  capture and paranoia
were built (`*.keep.rom`) but not run.

### Problems found

1. **BSP: `.data` copy depends on RAM byte 1.**  `bsp.h:75` declares
   the linker symbol `_copy_data_from_rom` (= 1, `linkcmds`) as
   `extern bool`, so start_c reads the byte *at address 1*
   (`tstb 1` at 0x97172 in hello.exe) instead of testing the symbol's
   value.  On a real MRM332 that byte is part of CPU32Bug's vector 0
   in RAM, nonzero by luck.  On a board with zeroed RAM the copy is
   skipped: `.data` stays zero, `BSP_output_char` (0x32d8) is NULL,
   `_Workspace_Handler_initialization` dies with
   `INTERNAL_ERROR_TOO_LITTLE_WORKSPACE` (gdb bt), and the fatal
   handler's printk jumps to 0 (`--watch-code 0`, return address
   0x906e8 in `rtems_putc`), running down RAM into an illegal
   instruction at 0x6530 and a cascade of vector 2/4.  Workaround
   (ours, shim): a RAM vector table at 0 with vector 0 = 0x00080000.
   Fix in the BSP would be `extern char _copy_data_from_rom[];` and
   test the address.
2. **BSP: mrm332 `linkcmds` lacks `KEEP` under `--gc-sections`.**
   RTEMS 6 links with `-Wl,--gc-sections` (spec/build/bsps/
   optldflags.yml).  mrm332's linkcmds lists `*crtn.o(.init)`,
   `.ctors`, `.dtors` without `KEEP`, so the linker drops crtn.o's
   `.init` (`unlk; rts`), crtbegin/crtend's `.init` calls and the
   `.ctors`/`.dtors` -1 sentinels.  `_init` (0xa0770 in hello.exe) is
   then `linkw %fp,#0` with no return: it falls through `_fini` and
   zero words into `.rodata` ("Hello World" = 0x4865, illegal):
   vector 4 at pc 0xa0780 (ticker: 0x99738).  Shown by relinking
   with and without `--gc-sections` (without: `_init` calls
   `frame_dummy`, `__do_global_ctors_aux`, then `unlk; rts`).  With
   KEEP only on `.init`/`.fini`, `__do_global_ctors_aux` walks past
   the missing `__CTOR_LIST__` sentinel and calls 0.  The shared m68k
   `linkcmds.base` and uC5282 have `KEEP`.  So the stock build's
   samples cannot run on any hardware.  Workaround (ours, scratch):
   `relink/linkcmds` = mrm332's with `KEEP (...)` on the
   `.init`/`.fini`/`.ctors`/`.dtors` lines; relink from the build's
   objects and libraries.
3. **BSP, not a problem for us: `bsp_reset` loops forever.**  Hello
   "exits" into a spin, not a halt; the run ends at `--seconds`.
4. **BSP: clock coarse and 9.86 % slow.**  `ckinit.c` counts each PIT
   interrupt as 1 ms (`microseconds_per_tick / 1000`), but PITM=9
   gives 1.0986 ms (its own comment says so), so RTEMS time runs
   slow: ticker's 35 RTEMS seconds end at about 39.2 s of board time.
   No timecounter / sub-tick read: nsecs's TOD and uptime pairs read
   identical (`--> 0:0`), nanoseconds always `...999999`.  The
   emulator's PIT matches the programmed period exactly.
5. **Not tested: SCI interrupts, RX.**  None of these samples opens
   the termios console for writing or reads stdin.  A sample that
   does (none among the built samples; fileio is not built for
   mrm332) would be the next test of QILR/QIVR and TX/RX interrupts.

Emulator bugs or gaps: **none found.**  Everything the BSP touched
(SIMCR, SYNCR with EDIV, SYPCR, PICR/PITR, ports C/E/F, DDRE/DDRF,
PEPAR/PFPAR, the SCI polled, the PIT at level 4 through VBR =
`M68Kvec`, STOP in the idle thread) behaved as the manuals say.
Speed: 40 s of ticker board time took 0.48 s wall.

## gen68331

2026-11-23.  A new BSP, `m68k/gen68331` (named as gen68340/gen68360),
started as a verbatim copy of mrm332, on local branch `mc683xx` off
RTEMS tag 6.3 in `~/src/rtems/rtems`; mrm332 stays stock.  Nothing
published.  Issue log: `~/src/rtems/ISSUES.md` (symptom, cause, fix
commit each).  Harness, all outside this repo: `~/src/rtems/harness/`
(`gen68331.toml`, `Makefile` for the samples' images,
`run-tests.py`, `results/results.{md,tsv}` and a `.out` per test,
`repro/` for minimal reproductions).  No emulator change, no tracked
mc683xx file touched.

Commits (each builds, `waf bspdefaults --rtems-bsps=m68k/gen68331`):

| commit | change |
| --- | --- |
| 54013c4422 | verbatim copy of mrm332 (bsps/ and spec/, new spec UIDs bspgen68331, tstgen68331) |
| e057f5a6cc | `_copy_data_from_rom` tested by value, not as the byte at address 1 |
| 0db45a5aed | linkcmds KEEP for .init/.fini/.ctors/.dtors/init-fini arrays/.eh_frame/.jcr/sysctl |
| 80dd95a499 | boots from reset, no monitor: vectors at ROM offset 0 (PC in the 0x80000 copy), watchdog off, CSBOOT ROM 512K at 0x80000, CS0 RAM 512K at 0, SCI for printk, ROM vectors copied to RAM; links ROM 0x80000, RAM 0x1000 |
| 6f05216573 | bsp_reset halts: double bus fault, halt monitor off: `reason=halted`, exit 3 |
| db515cc59a | clock: one PIT interrupt a tick, 81/82 PIT clocks diffused (never early, exact on average), GPT TCNT timecounter (sub-tick ns), `GEN68331_SYSTEM_CLOCK_HZ` = 16777216 default, `GEN68331_REFERENCE_CLOCK_HZ` = 32768 |
| 69eef5f9cf | polled SCI output busy-waits (it yielded: crashed pre-init fatals, garbled and reordered tests) |
| 13919da019 | linker sets aligned (sppercpudata01) |
| 23c6b12fb2 | SCI_DISABLE_INT_ALL 0xFF0F: closing the console no longer clears TE/RE |
| 0ff81c3715 | test states: tstsmallmem + tstnorfs, DOSFS RAM-disk tests out, spfatal26 and stringto01 expected-fail |
| f91940a904 | header renamed mrm332.h -> gen68331.h |
| 3325c387ad | `GEN68331_CONSOLE_BAUD` option (default 9600), also termios's initial speed |
| 20ffaeb70b | cpukit termios: canonical reads wait from the first open (RTEMS 6 regression: an interrupt-driven console read returned EOF when input paused, until a tcsetattr) |
| 3e95ef01d5 | `GEN68331_CONSOLE_POLLED` option selects sci.c's polled termios callbacks |

Owner decisions (2026-11-23): keep the double-bus-fault halt (no
runner flag); RAM stays at 0x1000 (first 4K unused: nothing at or near
NULL; comment in linkcmds, ISSUES.md).

Halt on shutdown: neither LPSTOP nor BGND ends a mc683xx-run run.
LPSTOP (and STOP) with interrupts masked sleeps to `--seconds` (exit 0,
`reason=budget`: the board takes `Stopped` as time passing); BGND
without BDM enabled is vector 4, and the runner cannot enable BDM.  A
halt can: `bsp_reset` sets SP odd and pushes; the address error's
stacking faults again (CPU32RM 6.3.1.4, 7.2.2.3); SYPCR is written
with HME clear so the SIM's halt monitor does not reset the chip
(MC68331UM 4.2.8, D.3.12).  hello ends at 0.69 s of board time:

```
cd ~/src/rtems/harness && make
/home/ch/src/mc683xx/target/release/mc683xx-run gen68331.toml --bind console=stdio --seconds 5 </dev/null
...
[ RTEMS shutdown ]
...
mc68331: stopped cycle=11609523 instructions=1363719 reason=halted
exit status 3
```

Clock: positions every 5 s are 83886080 cycles apart (16.777 MHz);
ticker ends at 36.1 s of board time for its 35 s; nsecs gives sub-tick
deltas (~100 us per `rtems_clock_get_tod`, soft 64-bit math); sp69
measures 600.15 ms for 60 ticks.  10 ms is not a whole number of PIT
clocks from 32.768 kHz (81.92), hence the diffusion; whole-clock ticks
(10.0098 ms) broke sptimecounter02, jittered exact-average ticks broke
sp69.

### Testsuite

`BUILD_TESTS = True` (explicit per-group `False` lines removed from
config.ini), clean build: 584 `.exe`, 44 `.norun`, so 540 run.
`~/src/rtems/harness/run-tests.py` packs each (objcopy -O binary) and
runs `mc683xx-run gen68331.toml --firmware <bin> --bind console=stdio
--seconds N` (120 s default, more for dhrystone, sprbtree01, crypt01,
whetstone), 18 in parallel, about 3 min wall.  PASS = END banner and
`reason=halted`/exit 3; HANG = `reason=budget`; FAIL otherwise; XFAIL a
non-pass of an EXPECTED_FAIL test.

Totals (540): **530 PASS, 10 XFAIL, 0 FAIL, 0 HANG.**  After the
four commits above, rerun (541 = 539 RTEMS tests + 2 harness rx tests,
whetstone skipped): **531 PASS, 10 XFAIL, 0 FAIL, 0 HANG.**

SCI receive test: `~/src/rtems/harness/rx/` (rx.c echoes each stdin line
as `got: [...]` until `quit`; input.txt is 200 `#` of padding while the
board boots, `hello rx 12345`, `quit`).  mc683xx-run feeds piped stdin
one byte per `--turn` (default 1 ms) to the console endpoint.
rx-interrupt (main build, default turn) and rx-polled (rx/build-polled,
`GEN68331_CONSOLE_POLLED = True`, `--turn 0.02`) both PASS on the
match; run-tests.py runs them as `harness/rx-*`.  Polled receive reads
one character a tick, so faster input overruns (at 2 ms per byte most
characters are lost, as expected of the SCI's single receive buffer).
XFAIL: 7 IMFS rename/symlink tests and psxfenv01 (RTEMS's own
expected-fail), spfatal26 (m68k port has no exception fatal source),
stringto01 (libgcc m68k `fpgnulib.c` `__truncdfsf2` ignores overflow
and inf: `(float)inf` = 1.0; `harness/repro/truncdfsf2.c`).
whetstone passes at 9738 s of board time (102.7 KIPS soft-float, 10 m
44 s wall), run separately with a 40000 s budget.

Before the BSP fixes the first full run was 468 PASS, 81 FAIL, 87 HANG.

### Emulator

**No suspected mc683xx bug** (`~/src/rtems/mc683xx-bugs.md`).  Newly
exercised beyond step 3: SCI interrupt-driven TX through termios
(QILR/QIVR), PITR rewrites taking effect at the period's end, GPT
TCNT/CPR, the double bus fault halt, the whole suite's integer and
soft-float code, SCI receive (interrupt-driven and polled) and SCBR at
38400.
