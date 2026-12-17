# RTEMS images for mc683xx's examples

Three prebuilt RTEMS 6.3 programs for the `m68k/gen68331` BSP, a board
file that runs them, and their console output, for mc683xx's
`examples/`.

| Path | What |
| --- | --- |
| `boards/rtems.toml` | The board: 512 Kbyte ROM, 512 Kbyte RAM, the SCI on a console |
| `boards/rtems-hello.bin` | RTEMS's `hello` sample: boot and polled console output |
| `boards/rtems-ticker.bin` | RTEMS's `ticker` sample: three tasks woken by the PIT's clock tick |
| `boards/rtems-rx.bin` | `harness/rx/rx.c`: interrupt-driven SCI input and output through termios |
| `rx-input.txt` | What to type at `rtems-rx.bin` |
| `golden/` | Each program's console, CR LF line ends as LF |
| `NOTICE`, `GPL-2.0.txt` | The licenses of what the images hold; they go wherever the images go |
| `Makefile` | Rebuilds the images (`make`) and goldens (`make goldens`), compares them (`make check`) |

## Running

With mc683xx-run 0.9.2, from this directory:

```text
mc683xx-run boards/rtems.toml --bind console=stdout
mc683xx-run boards/rtems.toml --firmware boards/rtems-ticker.bin \
    --bind console=stdout
mc683xx-run boards/rtems.toml --firmware boards/rtems-rx.bin \
    --bind console=stdio --input-after 1 <rx-input.txt
```

Each shuts down by halting the CPU (a double bus fault), so the exit
status is 3 and standard error ends with `reason=halted`:

| Image | Board time | Cycles | Instructions | Host time, unpaced |
| --- | --- | --- | --- | --- |
| hello | 0.650 s | 10901740 | 1013185 | 0.1 s |
| ticker | 36.047 s | 604774781 | 3669129 | 0.2 s |
| rx | 1.357 s | 22758885 | 1079092 | 0.1 s |

Runs repeat exactly.  The console's text does not depend on the cycle
counts, but it holds RTEMS's commit and the tools' versions, so another
build of RTEMS needs new goldens.

- rx has to be ready before its input arrives: `--input-after 1` waits
  for its `ready`, which comes within the first 0.5 s.
- With `console=stdio`, the runner reads piped input to its end before
  the run goes on; give it `</dev/null` if there is none.
- Two lines have a space at the end (`executing thread name: UI1 `).

## How the images were built

- RTEMS: <https://github.com/charlieh0tel/rtems>, branch `mc683xx`,
  commit 33d244fb4153c5a0250ecbfc0605e4ddc073e035: tag 6.3
  (de23ff5960decc2db58e75188a0ca28f4c6864d8) and 27 commits.  Its
  version string reads 6.0.0.
- RTEMS's options: `harness/config.ini`, with `-Os`.
- Toolchain: RTEMS Source Builder tag 6.3, commit
  10b4e2fa2358c884a086840e5a14f8ffafbb29d2, build set `6/rtems-m68k`:
  GCC 13.3.0, newlib 1b3dcfd, binutils 2.43.
- `harness/rx/rx.c` and `harness/rx/Makefile` for rx, with `-O2`.
- Each image is the program's `m68k-rtems6-objcopy -O binary`, with
  nothing stripped.  It starts with the vector table.

SHA-256:

```text
a44b7e200fb993a7c8ae759dcc81399e68f561dddd8f5c096e2eca405cc2f869  rtems-hello.bin
076c778e5cf052748294dd4d7e5999b98b2dcefc6a41bf0aa59982a5ec756785  rtems-ticker.bin
1d7f917b8ed0fab2a8657a480b97e0a1590fdbcc7f5f381f5ad012708cbac6b6  rtems-rx.bin
```

Builds of that commit in two directories gave the same images.

## Rebuilding

In a clone of `rtems-gen68331` with its submodule, from the top:

```text
./build.sh toolchain    # about 27 min on 20 cores, 10 GB while it builds
./build.sh runner
./build.sh rtems
make -C harness/rx
make -C example images goldens
```

`make -C example check` compares the committed images with the goldens
and needs only the runner.  If the RTEMS commit, the toolchain or the
programs change, update this file, and `NOTICE` from the programs' link
maps (`-Wl,-Map`).
