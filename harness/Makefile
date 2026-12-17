# gen68331 images for gen68331.toml: each program's objcopy -O binary,
# which starts with its vector table at ROM offset 0.
include paths.mk
SAMPLES := hello ticker nsecs base_sp unlimited paranoia capture

samples: $(SAMPLES:%=images/%.bin)

images/%.bin: $(RTEMS_BUILD)/testsuites/samples/%.exe
	@mkdir -p images
	$(RTEMS_OBJCOPY) -O binary $< $@

clean:
	rm -rf images
