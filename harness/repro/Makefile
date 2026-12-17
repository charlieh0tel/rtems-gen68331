# Minimal reproductions, linked against the gen68331 build tree.
RTEMS := $(HOME)/src/rtems/rtems
BUILD := $(RTEMS)/build/m68k/gen68331
BIN := $(HOME)/src/rtems/6/bin
CC := $(BIN)/m68k-rtems6-gcc
CFLAGS := -mcpu=cpu32 -O2 -g -qrtems -I$(BUILD)/include -I$(BUILD)/cpukit/include -I$(BUILD)/bsps/include -I$(RTEMS)/cpukit/include \
	-I$(RTEMS)/cpukit/score/cpu/m68k/include -I$(RTEMS)/bsps/include \
	-I$(RTEMS)/bsps/m68k/include -I$(RTEMS)/bsps/m68k/gen68331/include
LDFLAGS := -Wl,--gc-sections -B$(BUILD) -L$(BUILD) -L$(RTEMS)/bsps/m68k/gen68331/start -L$(RTEMS)/bsps/m68k/shared/start
%.exe: %.c
	$(CC) $(CFLAGS) $(LDFLAGS) $< -o $@ -lrtemsbsp -lrtemscpu -lm
.PRECIOUS: %.exe
%.bin: %.exe
	$(BIN)/m68k-rtems6-objcopy -O binary $< $@
