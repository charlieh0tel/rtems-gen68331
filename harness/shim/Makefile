# SPDX-License-Identifier: BSD-2-Clause
#
# Copyright (C) 2026 Christopher Hoover
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
# 1. Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
# 2. Redistributions in binary form must reproduce the above copyright
#    notice, this list of conditions and the following disclaimer in the
#    documentation and/or other materials provided with the distribution.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

# Interim: the CPU32Bug-standing shim at ROM offset 0, a gen68331 image
# at 0x10000.  NO_RAM_VECTORS: RAM left zero, as gen68331 must cope with.
CC := /usr/bin/m68k-linux-gnu-gcc
OBJCOPY := /usr/bin/m68k-linux-gnu-objcopy
include ../paths.mk
SAMPLES := $(RTEMS_BUILD)/testsuites/samples
CFLAGS := -mcpu=cpu32 -nostdlib -static -Wl,--build-id=none -Wa,--fatal-warnings -DNO_RAM_VECTORS
%.rom: shim.bin $(SAMPLES)/%.exe
	$(RTEMS_OBJCOPY) -O binary $(SAMPLES)/$*.exe $*.app.bin
	cp shim.bin $@; truncate -s 65536 $@; cat $*.app.bin >> $@
shim.elf: shim.S regs.h
	$(CC) $(CFLAGS) -Wl,-Ttext=0x80008,--section-start=.vectors=0x80000 -o $@ shim.S
shim.bin: shim.elf
	$(OBJCOPY) -O binary $< $@
