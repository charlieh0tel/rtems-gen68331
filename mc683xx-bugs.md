# Suspected mc683xx emulator bugs from the RTEMS testsuite

RTEMS 6.3 testsuite, gen68331 BSP (the submodule `rtems/`, branch
`mc683xx`), on mc683xx-run 0.9.2, board `harness/gen68331.toml`.

**None found.**  Every non-pass was traced to the BSP (fixed, see
`ISSUES.md`), to board size, or to RTEMS/toolchain expectations.
Latest run, 2026-12-16: 542 tests (540 RTEMS tests and 2 harness SCI
receive tests): 526 PASS, 16 XFAIL (expected-fail state), 0 FAIL, 0
HANG.

Exercised and consistent with the manuals: SIMCR, SYNCR (W/X/Y; SLOCK
always reads 1, so locking is not exercised),
SYPCR (write once, HME off), CSBOOT/CS0/CS1 moves while running from the
reset mirror (MC68331UM 4.8, Table 4-24), PICR/PITR including PITR
writes taking effect at the end of the current period (4.2.11), the
QSM SCI polled and interrupt-driven TX (QILR/QIVR, termios tests),
SCI receive, interrupt-driven and polled, from the runner's piped stdin
(RDRF, receive interrupts, overrun keeping the first character when the
polled console falls behind), SCBR honored at 9600 and 38400,
GPT TCNT with CPR written once (7.7), STOP in the idle thread, the
double bus fault halt (CPU32RM 6.3.1.4), and the CPU32 integer and
soft-float paths of the whole suite.

Runner behavior noted, not bugs (documented in
`crates/mc68331-run/src/main.rs` and `docs/host-guide.md`):

- STOP/LPSTOP with interrupts masked does not end a run: it lasts to
  `--seconds`, exit 0, `reason=budget` (the board treats `Stopped` as
  time passing).
- BGND without background mode enabled is an illegal instruction
  (vector 4); mc683xx-run has no flag to enable BDM at reset.
- So the only clean end a program can choose is a halt (double bus
  fault with the halt monitor off): exit status 3, `reason=halted`.
