# Step 0: the boot shim and a polled SCI hello, packed as rtems.bin:
# the shim at ROM offset 0, hello at 0x10000 (0x90000 once mapped).
CC := /usr/bin/m68k-linux-gnu-gcc
OBJCOPY := /usr/bin/m68k-linux-gnu-objcopy
CFLAGS := -mcpu=cpu32 -nostdlib -static -Wl,--build-id=none -Wa,--fatal-warnings
PROGRAM_OFFSET := 65536

all: step0.bin

shim.elf: shim.S regs.h
	$(CC) $(CFLAGS) -Wl,-Ttext=0x80008,--section-start=.vectors=0x80000 -o $@ shim.S
hello.elf: hello.S regs.h
	$(CC) $(CFLAGS) -Wl,-Ttext=0x90000 -o $@ hello.S
%.bin: %.elf
	$(OBJCOPY) -O binary $< $@
step0.bin: shim.bin hello.bin
	cp shim.bin $@
	truncate -s $(PROGRAM_OFFSET) $@
	cat hello.bin >> $@

clean:
	rm -f *.elf shim.bin hello.bin step0.bin
