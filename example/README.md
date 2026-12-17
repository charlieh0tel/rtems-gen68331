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
| hello | 0.634 s | 10622124 | 1565458 | 0.1 s |
| ticker | 36.025 s | 604383032 | 4874544 | 0.3 s |
| rx | 1.355 s | 22717055 | 1643352 | 0.1 s |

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
  commit 3e95ef01d5041ac1f7d3e90793ee804aa5a3efa0: tag 6.3
  (de23ff5960decc2db58e75188a0ca28f4c6864d8) and 14 commits.  Its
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
4d1a81b0edc10a650b9e755d0318700e739b1d951f6e43de682152e374e8c487  rtems-hello.bin
886f6afd4d62772a5d0d52c1eeac608d57fe8250a32e46815931be87c882b8b3  rtems-ticker.bin
8454d112f197f87db6e7e2f08dedd4f0f241121d604aed086e98660e265ac627  rtems-rx.bin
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
