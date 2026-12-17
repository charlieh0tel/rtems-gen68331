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
