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

# Minimal reproductions, linked against the gen68331 build tree.
include ../paths.mk
CFLAGS := -mcpu=cpu32 -O2 -g -qrtems -I$(RTEMS_BUILD)/include -I$(RTEMS_BUILD)/cpukit/include -I$(RTEMS_BUILD)/bsps/include -I$(RTEMS_SOURCE)/cpukit/include \
	-I$(RTEMS_SOURCE)/cpukit/score/cpu/m68k/include -I$(RTEMS_SOURCE)/bsps/include \
	-I$(RTEMS_SOURCE)/bsps/m68k/include -I$(RTEMS_SOURCE)/bsps/m68k/gen68331/include
LDFLAGS := -Wl,--gc-sections -B$(RTEMS_BUILD) -L$(RTEMS_BUILD) -L$(RTEMS_SOURCE)/bsps/m68k/gen68331/start -L$(RTEMS_SOURCE)/bsps/m68k/shared/start
%.exe: %.c
	$(RTEMS_CC) $(CFLAGS) $(LDFLAGS) $< -o $@ -lrtemsbsp -lrtemscpu -lm
.PRECIOUS: %.exe
%.bin: %.exe
	$(RTEMS_OBJCOPY) -O binary $< $@
