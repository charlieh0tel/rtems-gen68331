# gen68331 images for gen68331.toml: each program's objcopy -O binary,
# which starts with its vector table at ROM offset 0.
RTEMS_OBJCOPY := $(HOME)/src/rtems/6/bin/m68k-rtems6-objcopy
BUILD := $(HOME)/src/rtems/rtems/build/m68k/gen68331
SAMPLES := hello ticker nsecs base_sp unlimited paranoia capture

samples: $(SAMPLES:%=images/%.bin)

images/%.bin: $(BUILD)/testsuites/samples/%.exe
	@mkdir -p images
	$(RTEMS_OBJCOPY) -O binary $< $@

clean:
	rm -rf images
