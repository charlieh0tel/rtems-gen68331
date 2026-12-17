/*
 * The boot shim, at ROM offset 0, standing in for CPU32Bug: it maps
 * the MRM332's memory (RAM at 0, ROM at 0x80000) and jumps to the
 * program whose 0xbeefbeef header is at 0x90000.
 *
 * Out of reset CSBOOT decodes 1 Mbyte from $000000 (MC68331UM 4.8.4,
 * Table 4-24), so the 512 Kbyte ROM shows at 0 and again at 0x80000.
 * The shim is linked at 0x80000: the reset PC points into the upper
 * copy, which stays mapped after CSBARBT moves to 0x80000.
 */
#include "regs.h"

	.section .vectors, "a"
	.long	RAM_TOP			/* 0: reset SSP (CPU32RM 6.1.1, Table 6-1) */
	.long	reset			/* 1: reset PC, in the upper copy */

	.text
reset:
	/* The software watchdog off, the halt and bus monitors on, as
	 * mrm332's start_c.c writes it (its own write is then ignored:
	 * SYPCR takes one write after reset, MC68331UM D.3.12). */
	move.b	#SYPCR_HME + SYPCR_BME, SYPCR_ADDRESS
	/* CSBOOT first, so CS0 at 0 never overlaps it: 512 Kbytes at
	 * ROM_BASE, read only, fast termination, S/U (D.3.25, D.3.26). */
	move.w	#(ROM_BASE >> CSBAR_ADDRESS_SHIFT) + CSBAR_BLKSZ_512K, CSBARBT_ADDRESS
	move.w	#CSOR_BYTE_BOTH + CSOR_RW_READ + CSOR_DSACK_FAST + CSOR_SPACE_SU, CSORBT_ADDRESS
	/* RAM on CS0: 512 Kbytes at RAM_BASE, read/write, a 16-bit port
	 * (D.3.23, Table D-10). */
	move.w	#(RAM_BASE >> CSBAR_ADDRESS_SHIFT) + CSBAR_BLKSZ_512K, CSBAR0_ADDRESS
	move.w	#CSOR_BYTE_BOTH + CSOR_RW_BOTH + CSOR_DSACK_FAST + CSOR_SPACE_SU, CSOR0_ADDRESS
	or.w	#CSPAR0_CS0_16BIT, CSPAR0_ADDRESS
	/* The program's header, then its entry. */
	cmp.l	#PROGRAM_MAGIC, PROGRAM_BASE
	bne.s	no_program
	movea.l	PROGRAM_BASE + PROGRAM_ENTRY_OFFSET, %a0
	jmp	(%a0)
no_program:
	bgnd
