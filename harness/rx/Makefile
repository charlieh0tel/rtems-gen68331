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
