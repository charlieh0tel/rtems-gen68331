/* SPDX-License-Identifier: BSD-2-Clause */

/*
 * Copyright (C) 2026 Christopher Hoover
 *
 * Redistribution and use in source and binary forms, with or without
 * modification, are permitted provided that the following conditions
 * are met:
 * 1. Redistributions of source code must retain the above copyright
 *    notice, this list of conditions and the following disclaimer.
 * 2. Redistributions in binary form must reproduce the above copyright
 *    notice, this list of conditions and the following disclaimer in the
 *    documentation and/or other materials provided with the distribution.
 *
 * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
 * AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
 * IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
 * ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
 * LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
 * CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
 * SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
 * INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
 * CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
 * ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
 * POSSIBILITY OF SUCH DAMAGE.
 */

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
	/* The SCI as CPU32Bug leaves it: 9600 baud at mrm332's 25.17 MHz,
	 * 8N1, transmitter and receiver on (D.4.4, D.4.5).  mrm332 sets
	 * TE only when termios opens the console; printk before that
	 * (SCI_output_char, polled) relies on the monitor's setup. */
	move.w	#SCI_SCBR, SCCR0_ADDRESS
	move.w	#SCCR1_TE + SCCR1_RE, SCCR1_ADDRESS
	/* A vector table in RAM at 0, as CPU32Bug keeps one there: start_c
	 * copies vectors 4, 9, 31, 47 and 66 from it.  It also reads
	 * mrm332's `_copy_data_from_rom` (a linker symbol, 1, declared
	 * `extern bool` in bsp.h) as the byte at address 1, and copies
	 * .data from ROM only if that byte is nonzero: vector 0 here,
	 * RAM_TOP, gives 0x08.  Every other vector stops the CPU. */
#ifndef NO_RAM_VECTORS
	lea	RAM_BASE, %a0
	move.l	#RAM_TOP, (%a0)+
	move.w	#VECTOR_COUNT - 2, %d0
1:	move.l	#unexpected, (%a0)+
	dbra	%d0, 1b
#endif
	/* The program's header, then its entry. */
	cmp.l	#PROGRAM_MAGIC, PROGRAM_BASE
	bne.s	no_program
	movea.l	PROGRAM_BASE + PROGRAM_ENTRY_OFFSET, %a0
	jmp	(%a0)
no_program:
	bgnd

/* An exception the program did not take over: stop, interrupts masked
 * (CPU32RM 4.4, STOP).  --trace exceptions names the vector. */
unexpected:
	stop	#0x2700
	bra.s	unexpected
