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
 * MC68331 registers the RTEMS boot shim uses.  Addresses are
 * $YFFxxx with SIMCR MM set, as out of reset (MC68331UM D.3.1), so
 * Y = $F.  Register maps: MC68331UM Tables D-3 (SIM), D-13 (QSM).
 * Expressions use +, not |, the m68k assembler's comment character.
 */
#ifndef RTEMS_SHIM_REGS_H
#define RTEMS_SHIM_REGS_H

/* SIM, MC68331UM D.3. */
#define SYNCR_ADDRESS 0xfffa04   /* D.3.3 */
#define SYPCR_ADDRESS 0xfffa21   /* D.3.12, written once after reset */
#define CSPAR0_ADDRESS 0xfffa44  /* D.3.23 */
#define CSBARBT_ADDRESS 0xfffa48 /* D.3.25 */
#define CSORBT_ADDRESS 0xfffa4a  /* D.3.26 */
#define CSBAR0_ADDRESS 0xfffa4c  /* D.3.25, CSBAR[0:10] */
#define CSOR0_ADDRESS 0xfffa4e   /* D.3.26, CSOR[0:10] */

/* SYNCR fields (D.3.3): fsys = fref * 4 (Y + 1) * 2^(2W + X)
 * (MC68331UM 4.3.2). */
#define SYNCR_W (1 << 15)
#define SYNCR_X (1 << 14)
#define SYNCR_Y_SHIFT 8
#define SYNCR_SLOCK_BIT 3

/* SYPCR (D.3.12): SWE, bit 7, clear stops the software watchdog; HME
 * and BME on, as mrm332's start_c.c writes it. */
#define SYPCR_HME (1 << 3)
#define SYPCR_BME (1 << 2)

/* CSBARx: ADDR[23:11] in bits 15:3, BLKSZ in bits 2:0 (D.3.25). */
#define CSBAR_ADDRESS_SHIFT 8
#define CSBAR_BLKSZ_512K 0x6 /* Table D-11 */
/* CSORx fields (D.3.26, Table D-12). */
#define CSOR_BYTE_BOTH (0x3 << 13)
#define CSOR_RW_READ (0x1 << 11)
#define CSOR_RW_BOTH (0x3 << 11)
#define CSOR_DSACK_FAST (0xe << 6) /* fast termination */
#define CSOR_SPACE_SU (0x3 << 4)
/* CSPAR0 CSPA0[1], the CS0 field, bits 3:2; 11 a 16-bit port (D.3.23,
 * Table D-10). */
#define CSPAR0_CS0_16BIT (0x3 << 2)

/* QSM, MC68331UM D.4. */
#define SCCR0_ADDRESS 0xfffc08 /* D.4.4 */
#define SCCR1_ADDRESS 0xfffc0a /* D.4.5 */
#define SCSR_ADDRESS 0xfffc0c  /* D.4.6 */
#define SCDR_ADDRESS 0xfffc0e  /* D.4.7 */

/* SCCR1 bits (D.4.5); M, PE clear: 8N1. */
#define SCCR1_TE (1 << 3)
#define SCCR1_RE (1 << 2)
/* SCSR bits (D.4.6): TDRE, bit 8, is bit 0 of the high byte at SCSR;
 * TC, bit 7, bit 7 of the low byte at SCSR + 1. */
#define SCSR_TDRE_BIT 8
#define SCSR_TC_BIT 7

/* The MRM332 map: RAM 0-0x7ffff on CS0, ROM 0x80000-0xfffff on CSBOOT
 * after the shim; RTEMS's text at 0x90000 (mrm332 linkcmds). */
#define RAM_BASE 0x000000
#define RAM_TOP 0x080000
#define ROM_BASE 0x080000
#define PROGRAM_BASE 0x090000
/* mrm332 start.S's header: 0xbeefbeef, 0, start. */
#define PROGRAM_MAGIC 0xbeefbeef
#define PROGRAM_ENTRY_OFFSET 8
/* Vectors in the CPU32 table (CPU32RM 6.2.2, Table 6-1). */
#define VECTOR_COUNT 256

/* mrm332: a 32.768 kHz crystal, SYNCR W = 1, X = 1, Y = 0x17:
 * 32768 * 4 * 24 * 8 = 25165824 Hz.  Above the MC68331's rated 16.78
 * MHz (MC68331UM A, Table A-4); the MRM332 is a 25 MHz 68332. */
#define REFERENCE_HZ 32768
#define MRM_W 1
#define MRM_X 1
#define MRM_Y 0x17
/* SCBR = SYS_CLOCK / baud / 32 + 0.5, as mrm332 sci.c SciSetBaud:
 * 25165824 / 9600 / 32 + 0.5 = 82 (QSMRM 5.2.1, Equation 5-1). */
#define SCI_SCBR 82

#endif
