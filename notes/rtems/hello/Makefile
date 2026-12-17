# Step 3: the boot shim (standing in for CPU32Bug) and an RTEMS mrm332
# sample's binary, packed as <sample>.rom: the shim at ROM offset 0,
# the sample at 0x10000 (0x90000 once the shim maps the ROM there).
CC := /usr/bin/m68k-linux-gnu-gcc
OBJCOPY := /usr/bin/m68k-linux-gnu-objcopy
RTEMS_OBJCOPY := $(HOME)/src/rtems/toolchain/bin/m68k-rtems6-objcopy
SAMPLES := $(HOME)/src/rtems/rtems/build/m68k/mrm332/testsuites/samples
CFLAGS := -mcpu=cpu32 -nostdlib -static -Wl,--build-id=none -Wa,--fatal-warnings
PROGRAM_OFFSET := 65536
PROGRAMS := hello ticker nsecs base_sp unlimited paranoia capture

all: $(PROGRAMS:%=%.rom)

shim.elf: shim.S regs.h
	$(CC) $(CFLAGS) -Wl,-Ttext=0x80008,--section-start=.vectors=0x80000 -o $@ shim.S
shim.bin: shim.elf
	$(OBJCOPY) -O binary $< $@
%.app.bin: $(SAMPLES)/%.exe
	$(RTEMS_OBJCOPY) -O binary $< $@
%.rom: shim.bin %.app.bin
	cp shim.bin $@
	truncate -s $(PROGRAM_OFFSET) $@
	cat $*.app.bin >> $@

clean:
	rm -f shim.elf shim.bin *.app.bin *.rom
.PRECIOUS: %.app.bin

# The samples relinked with relink/linkcmds: mrm332's linkcmds with
# KEEP on .init and .fini, which -Wl,--gc-sections otherwise drops
# from crtbegin.o, crtend.o and crtn.o, leaving _init without its rts,
# and on .ctors and .dtors, whose -1 sentinels it drops likewise.
# Otherwise the samples' own link (RTEMS build c4che LDFLAGS, the
# samples group's ldflags and use-after).
RTEMS_GCC := $(HOME)/src/rtems/toolchain/bin/m68k-rtems6-gcc
RTEMS_SRC := $(HOME)/src/rtems/rtems
BUILD := $(RTEMS_SRC)/build/m68k/mrm332
LDFLAGS := -qrtems -mcpu=cpu32 -Wl,--gc-sections -Wl,--wrap=printf -Wl,--wrap=puts -Wl,--wrap=putchar \
	-Lrelink -L$(RTEMS_SRC)/bsps/m68k/shared/start -L$(RTEMS_SRC)/bsps/m68k/mrm332/start
relink/%.exe: relink/linkcmds
	$(RTEMS_GCC) $(LDFLAGS) $(wildcard $(BUILD)/testsuites/samples/$*/*.o) -o $@ -Wl,-Map=relink/$*.map -L$(BUILD) -lrtemstest -lrtemscpu -lrtemsbsp -lm
%.keep.app.bin: relink/%.exe
	$(RTEMS_OBJCOPY) -O binary $< $@
.PRECIOUS: relink/%.exe %.keep.app.bin
keep: $(PROGRAMS:%=%.keep.rom)
