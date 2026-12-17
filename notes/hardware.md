# Running on a real MC68331

The BSP has only run on the emulator.  This is what a board needs for it
to run unchanged, how to load a program, and what to check first.  UM is
MC68331UM.  Nothing here has been tried; run nothing on hardware without
the owner's yes.

## The board

| | Needs |
| --- | --- |
| Clock | A 32.768 kHz crystal on EXTAL and XTAL, with the filter on XFC and VDDSYN (UM 4.3).  MODCLK high at reset (UM 4.6.3.2) |
| ROM | 512 Kbyte, 16 bits wide, on CSBOOT |
| RAM | 512 Kbyte as two 256K x 8 parts: DATA[15:8] selected by CS0, DATA[7:0] by CS1.  Or one 16-bit part with CS0 as its upper and CS1 as its lower byte enable, if it can stay selected |
| Address | ADDR[18:1] to each memory's A[17:0].  ADDR0 is not used |
| Console | TXD and RXD through a level shifter, 9600 baud 8N1 |
| Debug | BKPT/DSCLK, IFETCH/DSI, IPIPE/DSO, FREEZE and RESET to the BDM adapter (UM 5.10.2) |

At reset the MCU reads its setup from the data bus (UM 4.6.3.1, Table
4-16).  The BSP wants the defaults, all pins high: DATA0 for a 16-bit
CSBOOT, DATA1 for CS0 and CS1, DATA11 for no test mode.  The internal
pull-ups are weak, and bus loading can pull a line low, so add pull-ups
if in doubt.

With DATA8 and DATA9 high, port E's and F's pins are bus control and
IRQ[7:1] inputs, which the BSP leaves so.  Pull up the unused ones, with
BERR and HALT: they are active low, and as inputs they must be driven
(UM 4.6.5.1).  IRQ7 cannot be masked, and any interrupt without a driver
is a fatal error.

Another size, address or width needs changes in `gen68331.h` and
`linkcmds`; so far only the wait states are options.

### Memory timing

At 16.78 MHz (UM Table A-6, note 15):

| | Wait states | From address | From chip select |
| --- | --- | --- | --- |
| ROM | 1 | 174.6 ns | 148.8 ns |
| RAM | 0 | 115.0 ns | 89.2 ns |

These are for the memory and any buffers together.  On a write, data is
good for at least 15 ns before and 15 ns after the chip select goes
away (Table A-6, 24 and 25): check the RAM's data setup and hold times.

## Loading a program

The image is the program's `objcopy -O binary`, for offset 0 of the ROM.

Background mode is on if BKPT is low when RESET is released (UM
4.6.3.3).  Out of reset CSBOOT covers 1 Mbyte at 0, reads and writes,
with 13 wait states (UM Table 4-24), so over BDM the debugger can reach
the ROM's socket at 0 with no setup:

- flash: give it the part's own programming commands;
- RAM in the ROM's place: write the image there, then reset.  This is
  the easiest for a first board, if the power stays on.

The start code makes CSBOOT read only and moves it to 0x80000, so reset
before loading again.

When a program ends, the BSP halts the CPU with a double bus fault.
With background mode on, the CPU enters it instead of halting (CPU32RM
Table 7-1).

## First checks, in order

1. Over BDM, before any program: registers read and write; SYNCR and the
   chip selects have their reset values.
2. Set up CS0 and CS1 as `start.S` does, then write and read back words
   and single bytes.  A byte write must leave its neighbor alone
   (`ISSUES.md`, 14).
3. `hello`: start-up, the clock, the SCI's baud rate.
4. `ticker` against a stopwatch: 35 s between its first and last lines.
5. `harness/rx`: serial input.
6. A BSP built for another clock, GEN68331_SYSTEM_CLOCK_HZ 14680064: the
   only way to exercise the wait for the synthesizer's lock
   (`ISSUES.md`, 21).
7. A scope on chip select and data, for the margins above.

Then the testsuite, which needs a host program to load each image and
collect its console; there is none yet.
