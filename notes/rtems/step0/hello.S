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
