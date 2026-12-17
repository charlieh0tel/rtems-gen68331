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
 * A polled SCI "hello" at 0x90000, entered as mrm332's RTEMS start is:
 * through its 0xbeefbeef, 0, start header.  It sets the clock and the
 * SCI as the mrm332 BSP does (start/start_c.c, console/sci.c).
 */
#include "regs.h"

	.text
	.long	PROGRAM_MAGIC
	.long	0
	.long	start

	.globl	start
start:
	ori.w	#0x0700, %sr		/* interrupts masked (CPU32RM 2.2) */
	moveq	#0, %d0
	movec	%d0, %vbr
	movea.l	#RAM_TOP, %sp
	/* SYNCR as start_c.c: W and Y, wait for SLOCK, then X too (D.3.3;
	 * SLOCK is in the low byte). */
	move.w	#(MRM_W << 15) + (MRM_Y << SYNCR_Y_SHIFT), SYNCR_ADDRESS
1:	btst	#SYNCR_SLOCK_BIT, SYNCR_ADDRESS + 1
	beq.s	1b
	move.w	#(MRM_W << 15) + (MRM_X << 14) + (MRM_Y << SYNCR_Y_SHIFT), SYNCR_ADDRESS
	/* Baud before enabling (D.4.4), then TE and RE, 8N1 (D.4.5). */
	move.w	#SCI_SCBR, SCCR0_ADDRESS
	move.w	#SCCR1_TE + SCCR1_RE, SCCR1_ADDRESS
	lea	message, %a0
	bsr.s	puts			/* the stack in RAM: CS0 works */
	/* RAM read back at 0, under the vectors CPU32Bug would hold. */
	move.l	#0x12345678, RAM_BASE
	cmp.l	#0x12345678, RAM_BASE
	bne.s	1f
	lea	ram_ok, %a0
	bsr.s	puts
1:	bra.s	1b

/* Writes the string at A0, polled, and waits for the last frame. */
puts:
	move.b	(%a0)+, %d0
	beq.s	2f
	/* Wait for TDRE, then write SCDR: reading SCSR, then writing
	 * SCDR, clears TDRE (D.4.6). */
1:	btst	#SCSR_TDRE_BIT - 8, SCSR_ADDRESS
	beq.s	1b
	move.w	%d0, SCDR_ADDRESS
	bra.s	puts
	/* TC: the last frame out (D.4.6). */
2:	btst	#SCSR_TC_BIT, SCSR_ADDRESS + 1
	beq.s	2b
	rts

message:
	.asciz	"hello\r\n"
ram_ok:
	.asciz	"ram ok\r\n"
