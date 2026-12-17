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

# The SCI receive test, rx.c, against two gen68331 builds: the
# interrupt-driven console (the main build tree) and the polled one
# (build-polled, configured from config-polled.ini with
# GEN68331_CONSOLE_POLLED = True; see run-tests.py).
include ../paths.mk
BUILD_interrupt := $(RTEMS_BUILD)
BUILD_polled := $(CURDIR)/build-polled/m68k/gen68331
cflags = -mcpu=cpu32 -O2 -g -qrtems -I$(1)/include -I$(1)/cpukit/include \
	-I$(1)/bsps/include -I$(RTEMS_SOURCE)/cpukit/include \
	-I$(RTEMS_SOURCE)/cpukit/score/cpu/m68k/include -I$(RTEMS_SOURCE)/bsps/include \
	-I$(RTEMS_SOURCE)/bsps/m68k/include -I$(RTEMS_SOURCE)/bsps/m68k/gen68331/include
ldflags = -Wl,--gc-sections -B$(1) -L$(1) -L$(RTEMS_SOURCE)/bsps/m68k/gen68331/start \
	-L$(RTEMS_SOURCE)/bsps/m68k/shared/start
libraries = $(1)/librtemstest.a $(1)/librtemsbsp.a $(1)/librtemscpu.a

all: rx-interrupt.bin rx-polled.bin

rx-interrupt.exe: $(call libraries,$(BUILD_interrupt))
rx-polled.exe: $(call libraries,$(BUILD_polled))
rx-%.exe: rx.c
	$(RTEMS_CC) $(call cflags,$(BUILD_$*)) $(call ldflags,$(BUILD_$*)) $< -o $@ \
		-lrtemstest -lrtemsbsp -lrtemscpu
rx-%.bin: rx-%.exe
	$(RTEMS_OBJCOPY) -O binary $< $@
.PRECIOUS: rx-%.exe
.PHONY: all
