# The SCI receive test, rx.c, against two gen68331 builds: the
# interrupt-driven console (the main build tree) and the polled one
# (build-polled, configured from config-polled.ini with
# GEN68331_CONSOLE_POLLED = True; see run-tests.py).
RTEMS := $(HOME)/src/rtems/rtems
BIN := $(HOME)/src/rtems/6/bin
CC := $(BIN)/m68k-rtems6-gcc
OBJCOPY := $(BIN)/m68k-rtems6-objcopy
BUILD_interrupt := $(RTEMS)/build/m68k/gen68331
BUILD_polled := $(CURDIR)/build-polled/m68k/gen68331
cflags = -mcpu=cpu32 -O2 -g -qrtems -I$(1)/include -I$(1)/cpukit/include \
	-I$(1)/bsps/include -I$(RTEMS)/cpukit/include \
	-I$(RTEMS)/cpukit/score/cpu/m68k/include -I$(RTEMS)/bsps/include \
	-I$(RTEMS)/bsps/m68k/include -I$(RTEMS)/bsps/m68k/gen68331/include
ldflags = -Wl,--gc-sections -B$(1) -L$(1) -L$(RTEMS)/bsps/m68k/gen68331/start \
	-L$(RTEMS)/bsps/m68k/shared/start

all: rx-interrupt.bin rx-polled.bin

rx-%.exe: rx.c
	$(CC) $(call cflags,$(BUILD_$*)) $(call ldflags,$(BUILD_$*)) $< -o $@ \
		-lrtemstest -lrtemsbsp -lrtemscpu
rx-%.bin: rx-%.exe
	$(OBJCOPY) -O binary $< $@
.PRECIOUS: rx-%.exe
.PHONY: all
