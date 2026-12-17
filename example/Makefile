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

# The RTEMS images for mc683xx's examples, and their console goldens,
# from the current gen68331 build (README.md).
SHELL := /bin/bash -o pipefail
include ../harness/paths.mk
MC683XX_RUN ?= $(ROOT)/runner/bin/mc683xx-run

NAMES := hello ticker rx
IMAGES := $(NAMES:%=boards/rtems-%.bin)

EXE_hello := $(RTEMS_BUILD)/testsuites/samples/hello.exe
EXE_ticker := $(RTEMS_BUILD)/testsuites/samples/ticker.exe
EXE_rx := ../harness/rx/rx-interrupt.exe

INPUT_hello := /dev/null
INPUT_ticker := /dev/null
INPUT_rx := rx-input.txt
FLAGS_rx := --input-after 1

# The runner's exit status when the CPU halts, as the BSP's shutdown
# makes it.
HALTED := 3

# $(call run,NAME): NAME's console, its CR LF line ends as LF.  Fails
# unless the run ends in a halt.
run = { $(MC683XX_RUN) boards/rtems.toml --firmware boards/rtems-$(1).bin \
	--bind console=stdio --seconds 60 $(FLAGS_$(1)) <$(INPUT_$(1)); \
	test $$? -eq $(HALTED); } | sed 's/\r$$//'

.PHONY: all images goldens check
all: images
images: $(IMAGES)

define image
boards/rtems-$(1).bin: $$(EXE_$(1))
	$$(RTEMS_OBJCOPY) -O binary $$< $$@
	chmod 644 $$@
endef
$(foreach name,$(NAMES),$(eval $(call image,$(name))))

# Rewrites the goldens from the images in boards/.
goldens: $(NAMES:%=golden-%)
golden-%:
	$(call run,$*) >golden/rtems-$*.golden.new
	mv golden/rtems-$*.golden.new golden/rtems-$*.golden

# Compares the images in boards/ with the goldens; builds nothing.
check: $(NAMES:%=check-%)
check-%:
	$(call run,$*) | diff -u golden/rtems-$*.golden -
