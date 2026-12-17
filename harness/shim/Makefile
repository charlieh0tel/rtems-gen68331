# Interim: the CPU32Bug-standing shim at ROM offset 0, a gen68331 image
# at 0x10000.  NO_RAM_VECTORS: RAM left zero, as gen68331 must cope with.
CC := /usr/bin/m68k-linux-gnu-gcc
OBJCOPY := /usr/bin/m68k-linux-gnu-objcopy
RTEMS_OBJCOPY := $(HOME)/src/rtems/6/bin/m68k-rtems6-objcopy
SAMPLES := $(HOME)/src/rtems/rtems/build/m68k/gen68331/testsuites/samples
CFLAGS := -mcpu=cpu32 -nostdlib -static -Wl,--build-id=none -Wa,--fatal-warnings -DNO_RAM_VECTORS
%.rom: shim.bin $(SAMPLES)/%.exe
	$(RTEMS_OBJCOPY) -O binary $(SAMPLES)/$*.exe $*.app.bin
	cp shim.bin $@; truncate -s 65536 $@; cat $*.app.bin >> $@
shim.elf: shim.S regs.h
	$(CC) $(CFLAGS) -Wl,-Ttext=0x80008,--section-start=.vectors=0x80000 -o $@ shim.S
shim.bin: shim.elf
	$(OBJCOPY) -O binary $< $@
