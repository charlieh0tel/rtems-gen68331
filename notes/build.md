# The toolchain

`build.sh toolchain` builds it.  This records the first build, on
2026-11-23.

## Versions

- RTEMS Source Builder (RSB): tag 6.3, commit
  10b4e2fa2358c884a086840e5a14f8ffafbb29d2, build set `6/rtems-m68k`.
  RSB calls itself "modified" in version strings whenever its clone has a
  detached HEAD.
- RTEMS: tag 6.3, commit de23ff5960decc2db58e75188a0ca28f4c6864d8.  Its
  version string reads 6.0.0.
- GCC 13.3.0 20240521, newlib 1b3dcfd, rtems-tools adf3e254d08f.  The
  multilibs include `mcpu32`.

## Time and disk

- Toolchain: 26 min 39 s on 20 cores, 9.8 GB at its peak, 2.4 GB
  installed.  RSB downloads 168 MB of sources.
- RTEMS, both gen68331 configurations with every test: about 25 s.

## Why not a Linux m68k GCC

RTEMS needs its own target: newlib configured for RTEMS, its headers and
specs, and a CPU32 multilib.  Ubuntu's `m68k-linux-gnu-gcc` has glibc,
no multilibs, and a 68020 libgcc.

## Warnings

Three in the BSP build, none fatal, all in shared RTEMS code:
`-Warray-bounds` in `bsps/shared/irq/irq-generic.c` and `irq-record.c`,
and an incompatible pointer type in `bsps/shared/start/setvec.c`.
