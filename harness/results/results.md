# gen68331 on mc683xx: test results

PASS 526, XFAIL 16, total 542

| group | test | outcome | state | reason | exit | board_s | budget_s | note |
|---|---|---|---|---|---|---|---|---|
| benchmarks | dhrystone | PASS | BENCHMARK | halted | 3 | 343.00 | 600.0 |  |
| benchmarks | whetstone | PASS | BENCHMARK | halted | 3 | 16436.97 | 40000.0 |  |
| bsps | ts-fatal-extension | PASS | EXPECTED_PASS | halted | 3 | 1.40 | 240.0 | FatalExtension *** |
| fstests | fsclose01 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| fstests | fsdosfsname02 | PASS | EXPECTED_PASS | halted | 3 | 1.86 | 240.0 |  |
| fstests | fsdosfswrite01 | PASS | EXPECTED_PASS | halted | 3 | 0.90 | 240.0 |  |
| fstests | fsfseeko01 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| fstests | fsimfsconfig01 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| fstests | fsimfsconfig02 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| fstests | fsimfsconfig03 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| fstests | fsimfsgeneric01 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| fstests | fsnofs01 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| fstests | imfs_fserror | PASS | EXPECTED_PASS | halted | 3 | 3.71 | 240.0 |  |
| fstests | imfs_fslink | PASS | EXPECTED_PASS | halted | 3 | 0.85 | 240.0 |  |
| fstests | imfs_fspatheval | PASS | EXPECTED_PASS | halted | 3 | 2.45 | 240.0 |  |
| fstests | imfs_fspermission | PASS | EXPECTED_PASS | halted | 3 | 2.79 | 240.0 |  |
| fstests | imfs_fsrdwr | PASS | EXPECTED_PASS | halted | 3 | 4.55 | 240.0 |  |
| fstests | imfs_fsrenameexisting | XFAIL | EXPECTED_FAIL | halted | 3 | 4.98 | 240.0 |  |
| fstests | imfs_fsrenamepermexisting | XFAIL | EXPECTED_FAIL | halted | 3 | 3.49 | 240.0 |  |
| fstests | imfs_fsrmdirparent | PASS | EXPECTED_PASS | halted | 3 | 0.96 | 240.0 |  |
| fstests | imfs_fsscandir01 | PASS | EXPECTED_PASS | halted | 3 | 0.75 | 240.0 |  |
| fstests | imfs_fssymlink | XFAIL | EXPECTED_FAIL | halted | 3 | 4.81 | 240.0 |  |
| fstests | imfs_fstime | PASS | EXPECTED_PASS | halted | 3 | 18.85 | 240.0 |  |
| fstests | mimfs_fserror | PASS | EXPECTED_PASS | halted | 3 | 3.74 | 240.0 |  |
| fstests | mimfs_fslink | PASS | EXPECTED_PASS | halted | 3 | 0.87 | 240.0 |  |
| fstests | mimfs_fspatheval | PASS | EXPECTED_PASS | halted | 3 | 2.47 | 240.0 |  |
| fstests | mimfs_fspermission | PASS | EXPECTED_PASS | halted | 3 | 2.81 | 240.0 |  |
| fstests | mimfs_fsrdwr | PASS | EXPECTED_PASS | halted | 3 | 5.16 | 240.0 |  |
| fstests | mimfs_fsrename | PASS | EXPECTED_PASS | halted | 3 | 3.15 | 240.0 |  |
| fstests | mimfs_fsrenameexisting | XFAIL | EXPECTED_FAIL | halted | 3 | 5.00 | 240.0 |  |
| fstests | mimfs_fsrenamelongname | PASS | EXPECTED_PASS | halted | 3 | 1.09 | 240.0 |  |
| fstests | mimfs_fsrenamemaxlinks | XFAIL | EXPECTED_FAIL | halted | 3 | 1.31 | 240.0 |  |
| fstests | mimfs_fsrenamepermexisting | XFAIL | EXPECTED_FAIL | halted | 3 | 3.51 | 240.0 |  |
| fstests | mimfs_fsrmdirparent | PASS | EXPECTED_PASS | halted | 3 | 0.98 | 240.0 |  |
| fstests | mimfs_fsscandir01 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 |  |
| fstests | mimfs_fssymlink | XFAIL | EXPECTED_FAIL | halted | 3 | 4.83 | 240.0 |  |
| fstests | mimfs_fstime | PASS | EXPECTED_PASS | halted | 3 | 18.87 | 240.0 |  |
| harness | rx-interrupt | PASS | EXPECTED_PASS | halted | 3 | 0.85 | 240.0 |  |
| harness | rx-polled | PASS | EXPECTED_PASS | halted | 3 | 4.72 | 240.0 |  |
| libtests | block01 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| libtests | block02 | PASS | EXPECTED_PASS | halted | 3 | 0.79 | 240.0 |  |
| libtests | block03 | PASS | EXPECTED_PASS | halted | 3 | 0.78 | 240.0 |  |
| libtests | block04 | PASS | EXPECTED_PASS | halted | 3 | 0.74 | 240.0 |  |
| libtests | block05 | PASS | EXPECTED_PASS | halted | 3 | 123.93 | 240.0 |  |
| libtests | block06 | PASS | EXPECTED_PASS | halted | 3 | 30.12 | 240.0 |  |
| libtests | block07 | PASS | EXPECTED_PASS | halted | 3 | 0.92 | 240.0 |  |
| libtests | block08 | PASS | EXPECTED_PASS | halted | 3 | 59.80 | 240.0 |  |
| libtests | block09 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| libtests | block10 | PASS | EXPECTED_PASS | halted | 3 | 4.92 | 240.0 |  |
| libtests | block11 | PASS | EXPECTED_PASS | halted | 3 | 0.94 | 240.0 |  |
| libtests | block12 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| libtests | block13 | PASS | EXPECTED_PASS | halted | 3 | 0.74 | 240.0 |  |
| libtests | block14 | PASS | EXPECTED_PASS | halted | 3 | 1.48 | 240.0 |  |
| libtests | block15 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| libtests | block16 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| libtests | block17 | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| libtests | bspcmdline01 | PASS | EXPECTED_PASS | halted | 3 | 2.87 | 240.0 |  |
| libtests | capture01 | PASS | EXPECTED_PASS | halted | 3 | 7.73 | 240.0 |  |
| libtests | complex | PASS | EXPECTED_PASS | halted | 3 | 2.65 | 240.0 |  |
| libtests | cpuuse | PASS | EXPECTED_PASS | halted | 3 | 23.08 | 240.0 |  |
| libtests | crypt01 | PASS | EXPECTED_PASS | halted | 3 | 4711.12 | 6000.0 |  |
| libtests | defaultconfig01 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| libtests | devfs01 | PASS | EXPECTED_PASS | halted | 3 | 0.62 | 240.0 |  |
| libtests | devfs04 | PASS | EXPECTED_PASS | halted | 3 | 1.02 | 240.0 |  |
| libtests | deviceio01 | PASS | EXPECTED_PASS | halted | 3 | 0.91 | 240.0 |  |
| libtests | devnullfatal01 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 | FATAL /DEV/NULL 1 *** |
| libtests | dumpbuf01 | PASS | EXPECTED_PASS | halted | 3 | 8.30 | 240.0 |  |
| libtests | exit01 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 | FATAL_SOURCE_EXIT) |
| libtests | exit02 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 | FATAL_SOURCE_EXIT) |
| libtests | flashdev01 | PASS | EXPECTED_PASS | halted | 3 | 0.75 | 240.0 |  |
| libtests | getentropy01 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| libtests | heapwalk | PASS | EXPECTED_PASS | halted | 3 | 2.46 | 240.0 |  |
| libtests | i2c01 | PASS | EXPECTED_PASS | halted | 3 | 4.69 | 240.0 |  |
| libtests | irqs01 | PASS | EXPECTED_PASS | halted | 3 | 1.55 | 240.0 |  |
| libtests | libfdt01 | PASS | EXPECTED_PASS | halted | 3 | 0.74 | 240.0 |  |
| libtests | libiofdopen | PASS | EXPECTED_PASS | halted | 3 | 0.74 | 240.0 | FATAL *** |
| libtests | malloc02 | PASS | EXPECTED_PASS | halted | 3 | 0.94 | 240.0 |  |
| libtests | malloc03 | PASS | EXPECTED_PASS | halted | 3 | 0.75 | 240.0 | FATAL *** |
| libtests | malloc04 | PASS | EXPECTED_PASS | halted | 3 | 0.80 | 240.0 |  |
| libtests | malloctest | PASS | EXPECTED_PASS | halted | 3 | 42.05 | 240.0 |  |
| libtests | math | PASS | EXPECTED_PASS | halted | 3 | 3.25 | 240.0 |  |
| libtests | mathf | PASS | EXPECTED_PASS | halted | 3 | 3.26 | 240.0 |  |
| libtests | mathl | PASS | EXPECTED_PASS | halted | 3 | 0.62 | 240.0 |  |
| libtests | md501 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| libtests | monitor | PASS | USER_INPUT | halted | 3 | 21.55 | 240.0 |  |
| libtests | monitor02 | PASS | EXPECTED_PASS | halted | 3 | 1.05 | 240.0 |  |
| libtests | mouse01 | PASS | EXPECTED_PASS | halted | 3 | 6.11 | 240.0 |  |
| libtests | newlib01 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| libtests | ofw01 | PASS | EXPECTED_PASS | halted | 3 | 0.94 | 240.0 |  |
| libtests | putenvtest | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| libtests | pwdgrp01 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| libtests | pwdgrp02 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| libtests | rbheap01 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| libtests | record01 | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| libtests | record03 | PASS | EXPECTED_PASS | halted | 3 | 1.23 | 240.0 |  |
| libtests | record04 | PASS | EXPECTED_PASS | halted | 3 | 1.96 | 240.0 |  |
| libtests | regulator01 | PASS | EXPECTED_PASS | halted | 3 | 10.36 | 240.0 |  |
| libtests | rtmonuse | PASS | EXPECTED_PASS | halted | 3 | 14.09 | 240.0 |  |
| libtests | sha | PASS | EXPECTED_PASS | halted | 3 | 3.48 | 240.0 |  |
| libtests | shell01 | PASS | EXPECTED_PASS | halted | 3 | 0.95 | 240.0 |  |
| libtests | sparsedisk01 | PASS | EXPECTED_PASS | halted | 3 | 0.98 | 240.0 |  |
| libtests | spi01 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| libtests | stackchk | PASS | EXPECTED_PASS | halted | 3 | 16.48 | 240.0 | fatal source |
| libtests | stackchk01 | PASS | EXPECTED_PASS | halted | 3 | 0.74 | 240.0 |  |
| libtests | stackchk02 | PASS | EXPECTED_PASS | halted | 3 | 0.93 | 240.0 |  |
| libtests | stackchk03 | PASS | EXPECTED_PASS | halted | 3 | 16.52 | 240.0 | fatal source |
| libtests | stackchk04 | PASS | EXPECTED_PASS | halted | 3 | 16.72 | 240.0 | fatal source |
| libtests | stringto01 | XFAIL | EXPECTED_FAIL | halted | 3 | 5.72 | 240.0 |  |
| libtests | tar01 | PASS | EXPECTED_PASS | halted | 3 | 6.82 | 240.0 |  |
| libtests | tar02 | PASS | EXPECTED_PASS | halted | 3 | 0.97 | 240.0 |  |
| libtests | tar03 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| libtests | termios | PASS | USER_INPUT | halted | 3 | 22.15 | 240.0 |  |
| libtests | termios01 | PASS | EXPECTED_PASS | halted | 3 | 21.19 | 240.0 |  |
| libtests | termios02 | PASS | EXPECTED_PASS | halted | 3 | 1.21 | 240.0 |  |
| libtests | termios03 | PASS | EXPECTED_PASS | halted | 3 | 5.34 | 240.0 |  |
| libtests | termios04 | PASS | EXPECTED_PASS | halted | 3 | 11.25 | 240.0 |  |
| libtests | termios05 | PASS | EXPECTED_PASS | halted | 3 | 23.56 | 240.0 |  |
| libtests | termios06 | PASS | EXPECTED_PASS | halted | 3 | 2.23 | 240.0 |  |
| libtests | termios07 | PASS | EXPECTED_PASS | halted | 3 | 5.99 | 240.0 |  |
| libtests | termios08 | PASS | EXPECTED_PASS | halted | 3 | 2.03 | 240.0 |  |
| libtests | termios09 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 |  |
| libtests | top | PASS | USER_INPUT | halted | 3 | 21.62 | 240.0 |  |
| libtests | ttest01 | PASS | EXPECTED_PASS | halted | 3 | 81.42 | 240.0 |  |
| libtests | ttest02 | PASS | EXPECTED_PASS | halted | 3 | 1.88 | 240.0 | Fatal |
| libtests | tztest | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| libtests | uid01 | PASS | EXPECTED_PASS | halted | 3 | 5.71 | 240.0 |  |
| psxtests | psx01 | PASS | EXPECTED_PASS | halted | 3 | 1.65 | 240.0 |  |
| psxtests | psx05 | PASS | EXPECTED_PASS | halted | 3 | 8.76 | 240.0 |  |
| psxtests | psx06 | PASS | EXPECTED_PASS | halted | 3 | 4.07 | 240.0 |  |
| psxtests | psx07 | PASS | EXPECTED_PASS | halted | 3 | 6.83 | 240.0 |  |
| psxtests | psx08 | PASS | EXPECTED_PASS | halted | 3 | 2.36 | 240.0 |  |
| psxtests | psx10 | PASS | EXPECTED_PASS | halted | 3 | 9.21 | 240.0 |  |
| psxtests | psx11 | PASS | EXPECTED_PASS | halted | 3 | 4.19 | 240.0 |  |
| psxtests | psx13 | PASS | EXPECTED_PASS | halted | 3 | 0.73 | 240.0 |  |
| psxtests | psx14 | PASS | EXPECTED_PASS | halted | 3 | 1.12 | 240.0 |  |
| psxtests | psx15 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| psxtests | psx16 | PASS | EXPECTED_PASS | halted | 3 | 2.75 | 240.0 |  |
| psxtests | psxautoinit01 | PASS | EXPECTED_PASS | halted | 3 | 0.86 | 240.0 |  |
| psxtests | psxautoinit02 | PASS | EXPECTED_PASS | halted | 3 | 1.18 | 240.0 |  |
| psxtests | psxbarrier01 | PASS | EXPECTED_PASS | halted | 3 | 4.53 | 240.0 |  |
| psxtests | psxcancel | PASS | EXPECTED_PASS | halted | 3 | 12.17 | 240.0 |  |
| psxtests | psxcancel01 | PASS | EXPECTED_PASS | halted | 3 | 1.26 | 240.0 |  |
| psxtests | psxchroot01 | PASS | EXPECTED_PASS | halted | 3 | 0.97 | 240.0 |  |
| psxtests | psxcleanup | PASS | EXPECTED_PASS | halted | 3 | 2.64 | 240.0 |  |
| psxtests | psxcleanup01 | PASS | EXPECTED_PASS | halted | 3 | 0.75 | 240.0 |  |
| psxtests | psxcleanup02 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| psxtests | psxclock | PASS | EXPECTED_PASS | halted | 3 | 11.71 | 240.0 |  |
| psxtests | psxclock01 | PASS | EXPECTED_PASS | halted | 3 | 1.65 | 240.0 |  |
| psxtests | psxclockrealtime01 | PASS | EXPECTED_PASS | halted | 3 | 7.70 | 240.0 |  |
| psxtests | psxconcurrency01 | PASS | EXPECTED_PASS | halted | 3 | 0.80 | 240.0 |  |
| psxtests | psxcond01 | PASS | EXPECTED_PASS | halted | 3 | 1.88 | 240.0 |  |
| psxtests | psxcond02 | PASS | EXPECTED_PASS | halted | 3 | 1.13 | 240.0 |  |
| psxtests | psxconfstr | PASS | EXPECTED_PASS | halted | 3 | 1.23 | 240.0 |  |
| psxtests | psxdevctl01 | PASS | EXPECTED_PASS | halted | 3 | 1.02 | 240.0 |  |
| psxtests | psxenosys | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| psxtests | psxfatal01 | PASS | EXPECTED_PASS | halted | 3 | 0.80 | 240.0 | FATAL 1 *** |
| psxtests | psxfatal02 | PASS | EXPECTED_PASS | halted | 3 | 0.81 | 240.0 | FATAL 2 *** |
| psxtests | psxfchx01 | PASS | EXPECTED_PASS | halted | 3 | 2.62 | 240.0 |  |
| psxtests | psxfenv01 | XFAIL | EXPECTED_FAIL | halted | 3 | 0.68 | 240.0 |  |
| psxtests | psxfile01 | PASS | EXPECTED_PASS | halted | 3 | 8.41 | 240.0 |  |
| psxtests | psxfile02 | PASS | EXPECTED_PASS | halted | 3 | 1.78 | 240.0 |  |
| psxtests | psxfilelock01 | PASS | EXPECTED_PASS | halted | 3 | 0.75 | 240.0 |  |
| psxtests | psxftw01 | PASS | EXPECTED_PASS | halted | 3 | 1.46 | 240.0 |  |
| psxtests | psxgetattrnp01 | PASS | EXPECTED_PASS | halted | 3 | 1.65 | 240.0 |  |
| psxtests | psxgetrusage01 | PASS | EXPECTED_PASS | halted | 3 | 0.95 | 240.0 |  |
| psxtests | psxglobalcon01 | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| psxtests | psxglobalcon02 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| psxtests | psxid01 | PASS | EXPECTED_PASS | halted | 3 | 1.20 | 240.0 |  |
| psxtests | psximfs01 | PASS | EXPECTED_PASS | halted | 3 | 2.27 | 240.0 |  |
| psxtests | psximfs02 | PASS | EXPECTED_PASS | halted | 3 | 1.94 | 240.0 |  |
| psxtests | psxinttypes01 | PASS | EXPECTED_PASS | halted | 3 | 1.94 | 240.0 |  |
| psxtests | psxkey01 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtests | psxkey02 | PASS | EXPECTED_PASS | halted | 3 | 0.78 | 240.0 |  |
| psxtests | psxkey03 | PASS | EXPECTED_PASS | halted | 3 | 2.00 | 240.0 |  |
| psxtests | psxkey04 | PASS | EXPECTED_PASS | halted | 3 | 1.56 | 240.0 |  |
| psxtests | psxkey05 | PASS | EXPECTED_PASS | halted | 3 | 1.01 | 240.0 |  |
| psxtests | psxkey06 | PASS | EXPECTED_PASS | halted | 3 | 2.03 | 240.0 |  |
| psxtests | psxkey07 | PASS | EXPECTED_PASS | halted | 3 | 2.01 | 240.0 |  |
| psxtests | psxkey08 | PASS | EXPECTED_PASS | halted | 3 | 1.05 | 240.0 |  |
| psxtests | psxkey09 | PASS | EXPECTED_PASS | halted | 3 | 1.63 | 240.0 |  |
| psxtests | psxkey10 | PASS | EXPECTED_PASS | halted | 3 | 1.60 | 240.0 |  |
| psxtests | psxmmap01 | PASS | EXPECTED_PASS | halted | 3 | 1.09 | 240.0 |  |
| psxtests | psxmount | PASS | EXPECTED_PASS | halted | 3 | 4.91 | 240.0 |  |
| psxtests | psxmsgq01 | PASS | EXPECTED_PASS | halted | 3 | 11.72 | 240.0 |  |
| psxtests | psxmsgq02 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| psxtests | psxmsgq03 | PASS | EXPECTED_PASS | halted | 3 | 2.81 | 240.0 |  |
| psxtests | psxmsgq04 | PASS | EXPECTED_PASS | halted | 3 | 1.04 | 240.0 |  |
| psxtests | psxmutexattr01 | PASS | EXPECTED_PASS | halted | 3 | 1.81 | 240.0 |  |
| psxtests | psxndbm01 | PASS | EXPECTED_PASS | halted | 3 | 1.86 | 240.0 |  |
| psxtests | psxobj01 | PASS | EXPECTED_PASS | halted | 3 | 0.83 | 240.0 |  |
| psxtests | psxonce01 | PASS | EXPECTED_PASS | halted | 3 | 0.94 | 240.0 |  |
| psxtests | psxpasswd01 | PASS | EXPECTED_PASS | halted | 3 | 1.87 | 240.0 |  |
| psxtests | psxpasswd02 | PASS | EXPECTED_PASS | halted | 3 | 1.52 | 240.0 |  |
| psxtests | psxpipe01 | PASS | EXPECTED_PASS | halted | 3 | 1.09 | 240.0 |  |
| psxtests | psxrdwrv | PASS | EXPECTED_PASS | halted | 3 | 1.45 | 240.0 |  |
| psxtests | psxreaddir | PASS | EXPECTED_PASS | halted | 3 | 10.15 | 240.0 |  |
| psxtests | psxrwlock01 | PASS | EXPECTED_PASS | halted | 3 | 35.14 | 240.0 |  |
| psxtests | psxsem01 | PASS | EXPECTED_PASS | halted | 3 | 2.24 | 240.0 |  |
| psxtests | psxshm01 | PASS | EXPECTED_PASS | halted | 3 | 0.74 | 240.0 |  |
| psxtests | psxshm02 | PASS | EXPECTED_PASS | halted | 3 | 0.74 | 240.0 |  |
| psxtests | psxspin01 | PASS | EXPECTED_PASS | halted | 3 | 1.37 | 240.0 |  |
| psxtests | psxstack01 | PASS | EXPECTED_PASS | halted | 3 | 1.26 | 240.0 |  |
| psxtests | psxstack02 | PASS | EXPECTED_PASS | halted | 3 | 1.26 | 240.0 |  |
| psxtests | psxstat | PASS | EXPECTED_PASS | halted | 3 | 87.69 | 240.0 |  |
| psxtests | psxstrsignal01 | PASS | EXPECTED_PASS | halted | 3 | 1.90 | 240.0 |  |
| psxtests | psxsysconf | PASS | EXPECTED_PASS | halted | 3 | 0.88 | 240.0 |  |
| psxtests | psxthreadname01 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| psxtests | psxtime | PASS | EXPECTED_PASS | halted | 3 | 41.10 | 240.0 |  |
| psxtests | psxtimes01 | PASS | EXPECTED_PASS | halted | 3 | 0.81 | 240.0 |  |
| psxtmtests | psxtmbarrier01 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| psxtmtests | psxtmbarrier02 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| psxtmtests | psxtmbarrier03 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmbarrier04 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmbarrierattr01 | PASS | EXPECTED_PASS | halted | 3 | 0.83 | 240.0 |  |
| psxtmtests | psxtmcleanup01 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| psxtmtests | psxtmclocknanosleep01 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmclocknanosleep02 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmclocknanosleep03 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmcond01 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| psxtmtests | psxtmcond02 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| psxtmtests | psxtmcond03 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmcond04 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| psxtmtests | psxtmcond05 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| psxtmtests | psxtmcond06 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| psxtmtests | psxtmcond07 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmcond08 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmcond09 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| psxtmtests | psxtmcond10 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmkey01 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| psxtmtests | psxtmkey02 | PASS | EXPECTED_PASS | halted | 3 | 0.75 | 240.0 |  |
| psxtmtests | psxtmmq01 | PASS | EXPECTED_PASS | halted | 3 | 0.91 | 240.0 |  |
| psxtmtests | psxtmmqrcvblock01 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmmqrcvblock02 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| psxtmtests | psxtmmutex01 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| psxtmtests | psxtmmutex02 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| psxtmtests | psxtmmutex03 | PASS | EXPECTED_PASS | halted | 3 | 0.94 | 240.0 |  |
| psxtmtests | psxtmmutex04 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmmutex05 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmmutex06 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmmutex07 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 |  |
| psxtmtests | psxtmmutexattr01 | PASS | EXPECTED_PASS | halted | 3 | 1.11 | 240.0 |  |
| psxtmtests | psxtmnanosleep01 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| psxtmtests | psxtmnanosleep02 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmonce01 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| psxtmtests | psxtmrwlock01 | PASS | EXPECTED_PASS | halted | 3 | 1.11 | 240.0 |  |
| psxtmtests | psxtmrwlock02 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmrwlock03 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| psxtmtests | psxtmrwlock04 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmrwlock05 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| psxtmtests | psxtmrwlock06 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmrwlock07 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| psxtmtests | psxtmsem01 | PASS | EXPECTED_PASS | halted | 3 | 0.91 | 240.0 |  |
| psxtmtests | psxtmsem02 | PASS | EXPECTED_PASS | halted | 3 | 0.78 | 240.0 |  |
| psxtmtests | psxtmsem03 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmsem04 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmsem05 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmsleep01 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| psxtmtests | psxtmsleep02 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| psxtmtests | psxtmthread01 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmthread02 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmthread03 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| psxtmtests | psxtmthread04 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| psxtmtests | psxtmthread05 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| psxtmtests | psxtmthread06 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| psxtmtests | psxtmthreadattr01 | PASS | EXPECTED_PASS | halted | 3 | 1.34 | 240.0 |  |
| rhealstone | rhdeadlockbrk | PASS | EXPECTED_PASS | halted | 3 | 62.12 | 240.0 |  |
| rhealstone | rhilatency | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| rhealstone | rhmlatency | PASS | EXPECTED_PASS | halted | 3 | 18.63 | 240.0 |  |
| rhealstone | rhsemshuffle | PASS | EXPECTED_PASS | halted | 3 | 147.13 | 240.0 |  |
| rhealstone | rhtaskpreempt | PASS | EXPECTED_PASS | halted | 3 | 23.17 | 240.0 |  |
| rhealstone | rhtaskswitch | PASS | EXPECTED_PASS | halted | 3 | 20.88 | 240.0 |  |
| samples | base_sp | PASS | EXPECTED_PASS | halted | 3 | 0.81 | 240.0 |  |
| samples | capture | PASS | USER_INPUT | halted | 3 | 21.66 | 240.0 |  |
| samples | hello | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| samples | nsecs | PASS | EXPECTED_PASS | halted | 3 | 6.76 | 240.0 |  |
| samples | paranoia | PASS | EXPECTED_PASS | halted | 3 | 9.36 | 240.0 |  |
| samples | ticker | PASS | EXPECTED_PASS | halted | 3 | 36.05 | 240.0 |  |
| samples | unlimited | PASS | EXPECTED_PASS | halted | 3 | 22.55 | 240.0 |  |
| sptests | sp01 | PASS | EXPECTED_PASS | halted | 3 | 36.02 | 240.0 |  |
| sptests | sp02 | PASS | EXPECTED_PASS | halted | 3 | 7.19 | 240.0 |  |
| sptests | sp03 | PASS | EXPECTED_PASS | halted | 3 | 18.19 | 240.0 |  |
| sptests | sp04 | PASS | EXPECTED_PASS | halted | 3 | 21.01 | 240.0 |  |
| sptests | sp05 | PASS | EXPECTED_PASS | halted | 3 | 31.40 | 240.0 |  |
| sptests | sp06 | PASS | EXPECTED_PASS | halted | 3 | 11.11 | 240.0 |  |
| sptests | sp07 | PASS | EXPECTED_PASS | halted | 3 | 1.82 | 240.0 |  |
| sptests | sp08 | PASS | EXPECTED_PASS | halted | 3 | 2.32 | 240.0 |  |
| sptests | sp11 | PASS | EXPECTED_PASS | halted | 3 | 13.71 | 240.0 |  |
| sptests | sp12 | PASS | EXPECTED_PASS | halted | 3 | 36.37 | 240.0 |  |
| sptests | sp13 | PASS | EXPECTED_PASS | halted | 3 | 38.46 | 240.0 |  |
| sptests | sp14 | PASS | EXPECTED_PASS | halted | 3 | 4.16 | 240.0 |  |
| sptests | sp15 | PASS | EXPECTED_PASS | halted | 3 | 1.60 | 240.0 |  |
| sptests | sp16 | PASS | EXPECTED_PASS | halted | 3 | 6.70 | 240.0 |  |
| sptests | sp17 | PASS | EXPECTED_PASS | halted | 3 | 0.84 | 240.0 |  |
| sptests | sp18 | PASS | EXPECTED_PASS | halted | 3 | 0.76 | 240.0 |  |
| sptests | sp19 | PASS | EXPECTED_PASS | halted | 3 | 17.65 | 240.0 |  |
| sptests | sp20 | PASS | EXPECTED_PASS | halted | 3 | 100.59 | 240.0 |  |
| sptests | sp2038 | PASS | EXPECTED_PASS | halted | 3 | 41.47 | 240.0 |  |
| sptests | sp21 | PASS | EXPECTED_PASS | halted | 3 | 2.14 | 240.0 |  |
| sptests | sp22 | PASS | EXPECTED_PASS | halted | 3 | 12.54 | 240.0 |  |
| sptests | sp23 | PASS | EXPECTED_PASS | halted | 3 | 1.00 | 240.0 |  |
| sptests | sp24 | PASS | EXPECTED_PASS | halted | 3 | 35.62 | 240.0 |  |
| sptests | sp25 | PASS | EXPECTED_PASS | halted | 3 | 2.82 | 240.0 |  |
| sptests | sp26 | PASS | EXPECTED_PASS | halted | 3 | 11.80 | 240.0 |  |
| sptests | sp27 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 |  |
| sptests | sp27a | PASS | EXPECTED_PASS | halted | 3 | 0.78 | 240.0 |  |
| sptests | sp29 | PASS | EXPECTED_PASS | halted | 3 | 10.70 | 240.0 |  |
| sptests | sp30 | PASS | EXPECTED_PASS | halted | 3 | 35.74 | 240.0 |  |
| sptests | sp31 | PASS | EXPECTED_PASS | halted | 3 | 17.50 | 240.0 |  |
| sptests | sp32 | PASS | EXPECTED_PASS | halted | 3 | 28.66 | 240.0 |  |
| sptests | sp33 | PASS | EXPECTED_PASS | halted | 3 | 7.10 | 240.0 |  |
| sptests | sp34 | PASS | EXPECTED_PASS | halted | 3 | 6.98 | 240.0 |  |
| sptests | sp35 | PASS | EXPECTED_PASS | halted | 3 | 12.70 | 240.0 |  |
| sptests | sp37 | PASS | EXPECTED_PASS | halted | 3 | 1.49 | 240.0 |  |
| sptests | sp38 | PASS | EXPECTED_PASS | halted | 3 | 0.80 | 240.0 |  |
| sptests | sp40 | PASS | EXPECTED_PASS | halted | 3 | 1.43 | 240.0 |  |
| sptests | sp41 | PASS | EXPECTED_PASS | halted | 3 | 0.85 | 240.0 |  |
| sptests | sp42 | PASS | EXPECTED_PASS | halted | 3 | 5.92 | 240.0 |  |
| sptests | sp43 | PASS | EXPECTED_PASS | halted | 3 | 5.40 | 240.0 |  |
| sptests | sp44 | PASS | EXPECTED_PASS | halted | 3 | 2.36 | 240.0 |  |
| sptests | sp45 | PASS | EXPECTED_PASS | halted | 3 | 2.96 | 240.0 |  |
| sptests | sp46 | PASS | EXPECTED_PASS | halted | 3 | 1.72 | 240.0 |  |
| sptests | sp48 | PASS | EXPECTED_PASS | halted | 3 | 2.83 | 240.0 |  |
| sptests | sp49 | PASS | EXPECTED_PASS | halted | 3 | 0.73 | 240.0 |  |
| sptests | sp50 | PASS | EXPECTED_PASS | halted | 3 | 9.73 | 240.0 |  |
| sptests | sp51 | PASS | EXPECTED_PASS | halted | 3 | 0.88 | 240.0 |  |
| sptests | sp52 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| sptests | sp53 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| sptests | sp54 | PASS | EXPECTED_PASS | halted | 3 | 0.97 | 240.0 |  |
| sptests | sp55 | PASS | EXPECTED_PASS | halted | 3 | 0.84 | 240.0 |  |
| sptests | sp56 | PASS | EXPECTED_PASS | halted | 3 | 0.76 | 240.0 |  |
| sptests | sp57 | PASS | EXPECTED_PASS | halted | 3 | 1.82 | 240.0 |  |
| sptests | sp58 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| sptests | sp59 | PASS | EXPECTED_PASS | halted | 3 | 3.04 | 240.0 |  |
| sptests | sp60 | PASS | EXPECTED_PASS | halted | 3 | 1.91 | 240.0 |  |
| sptests | sp62 | PASS | EXPECTED_PASS | halted | 3 | 2.99 | 240.0 |  |
| sptests | sp63 | PASS | EXPECTED_PASS | halted | 3 | 46.21 | 240.0 |  |
| sptests | sp64 | PASS | EXPECTED_PASS | halted | 3 | 0.82 | 240.0 |  |
| sptests | sp65 | PASS | EXPECTED_PASS | halted | 3 | 1.77 | 240.0 |  |
| sptests | sp66 | PASS | EXPECTED_PASS | halted | 3 | 1.77 | 240.0 |  |
| sptests | sp67 | PASS | EXPECTED_PASS | halted | 3 | 1.01 | 240.0 |  |
| sptests | sp68 | PASS | EXPECTED_PASS | halted | 3 | 1.23 | 240.0 |  |
| sptests | sp69 | PASS | EXPECTED_PASS | halted | 3 | 4.66 | 240.0 |  |
| sptests | sp70 | PASS | EXPECTED_PASS | halted | 3 | 0.93 | 240.0 |  |
| sptests | sp72 | PASS | EXPECTED_PASS | halted | 3 | 1.70 | 240.0 |  |
| sptests | sp73 | PASS | EXPECTED_PASS | halted | 3 | 15.76 | 240.0 |  |
| sptests | sp74 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| sptests | sp75 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| sptests | sp76 | PASS | EXPECTED_PASS | halted | 3 | 0.80 | 240.0 |  |
| sptests | sp77 | PASS | EXPECTED_PASS | halted | 3 | 0.62 | 240.0 |  |
| sptests | spassoc01 | PASS | EXPECTED_PASS | halted | 3 | 2.13 | 240.0 |  |
| sptests | spatomic01 | PASS | EXPECTED_PASS | halted | 3 | 0.94 | 240.0 |  |
| sptests | spcache01 | PASS | EXPECTED_PASS | halted | 3 | 2.20 | 240.0 |  |
| sptests | spcbssched01 | PASS | EXPECTED_PASS | halted | 3 | 36.00 | 240.0 |  |
| sptests | spcbssched02 | PASS | EXPECTED_PASS | halted | 3 | 4.37 | 240.0 |  |
| sptests | spcbssched03 | PASS | EXPECTED_PASS | halted | 3 | 17.23 | 240.0 |  |
| sptests | spchain | PASS | EXPECTED_PASS | halted | 3 | 1.40 | 240.0 |  |
| sptests | spclock_err01 | PASS | EXPECTED_PASS | halted | 3 | 1.86 | 240.0 |  |
| sptests | spclock_err02 | PASS | EXPECTED_PASS | halted | 3 | 6.62 | 240.0 |  |
| sptests | spclock_todhook01 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| sptests | spconfig01 | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| sptests | spconfig02 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| sptests | spconsole01 | XFAIL | EXPECTED_FAIL | halted | 3 | 43.97 | 240.0 |  |
| sptests | spcontext01 | PASS | EXPECTED_PASS | halted | 3 | 33.07 | 240.0 |  |
| sptests | spcpucounter01 | PASS | EXPECTED_PASS | halted | 3 | 202.53 | 240.0 |  |
| sptests | spcpuset01 | PASS | EXPECTED_PASS | halted | 3 | 2.25 | 240.0 |  |
| sptests | spcxx01 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| sptests | spedfsched01 | PASS | EXPECTED_PASS | halted | 3 | 36.00 | 240.0 |  |
| sptests | spedfsched02 | PASS | EXPECTED_PASS | halted | 3 | 21.56 | 240.0 |  |
| sptests | spedfsched03 | PASS | EXPECTED_PASS | halted | 3 | 17.23 | 240.0 |  |
| sptests | spedfsched04 | PASS | EXPECTED_PASS | halted | 3 | 6.48 | 240.0 |  |
| sptests | sperror01 | PASS | EXPECTED_PASS | halted | 3 | 1.04 | 240.0 | fatal error, exiting |
| sptests | sperror02 | PASS | EXPECTED_PASS | halted | 3 | 0.80 | 240.0 | fatal error, aborting |
| sptests | sperror03 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 | FATAL *** |
| sptests | spevent_err03 | PASS | EXPECTED_PASS | halted | 3 | 5.27 | 240.0 | FATAL *** |
| sptests | speventsystem01 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| sptests | speventtransient01 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| sptests | spextensions01 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| sptests | spfatal01 | PASS | EXPECTED_PASS | halted | 3 | 0.78 | 240.0 | FATAL 1 *** |
| sptests | spfatal03 | PASS | EXPECTED_PASS | halted | 3 | 0.87 | 240.0 | FATAL 3 *** |
| sptests | spfatal04 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 | FATAL 4 *** |
| sptests | spfatal05 | PASS | EXPECTED_PASS | halted | 3 | 0.76 | 240.0 | FATAL 5 *** |
| sptests | spfatal09 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 | FATAL 9 *** |
| sptests | spfatal10 | PASS | EXPECTED_PASS | halted | 3 | 0.84 | 240.0 | FATAL 10 *** |
| sptests | spfatal11 | PASS | EXPECTED_PASS | halted | 3 | 0.82 | 240.0 | FATAL 11 *** |
| sptests | spfatal12 | PASS | EXPECTED_PASS | halted | 3 | 0.73 | 240.0 | FATAL 12 *** |
| sptests | spfatal14 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 | FATAL 14 *** |
| sptests | spfatal15 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 | FATAL 15 *** |
| sptests | spfatal26 | XFAIL | EXPECTED_FAIL | halted | 3 | 0.68 | 240.0 | FATAL 26 *** |
| sptests | spfatal28 | PASS | EXPECTED_PASS | halted | 3 | 0.78 | 240.0 | FATAL 28 *** |
| sptests | spfatal29 | PASS | EXPECTED_PASS | halted | 3 | 0.79 | 240.0 | FATAL 29 *** |
| sptests | spfatal30 | PASS | EXPECTED_PASS | halted | 3 | 0.62 | 240.0 | FATAL 30 *** |
| sptests | spfatal31 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 | FATAL 31 *** |
| sptests | spfatal32 | PASS | EXPECTED_PASS | halted | 3 | 0.76 | 240.0 | FATAL 32 *** |
| sptests | spfatal33 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 | FATAL 33 *** |
| sptests | spfatal34 | PASS | EXPECTED_PASS | halted | 3 | 0.79 | 240.0 | FATAL 34 *** |
| sptests | spfatal36 | PASS | EXPECTED_PASS | halted | 3 | 0.74 | 240.0 | FATAL 36 *** |
| sptests | spfifo01 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 |  |
| sptests | spfifo02 | PASS | EXPECTED_PASS | halted | 3 | 2.53 | 240.0 |  |
| sptests | spfifo03 | PASS | EXPECTED_PASS | halted | 3 | 3.13 | 240.0 |  |
| sptests | spfifo04 | PASS | EXPECTED_PASS | halted | 3 | 1.04 | 240.0 |  |
| sptests | spfifo05 | PASS | EXPECTED_PASS | halted | 3 | 1.89 | 240.0 |  |
| sptests | spfreechain01 | PASS | EXPECTED_PASS | halted | 3 | 0.77 | 240.0 |  |
| sptests | spglobalcon01 | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| sptests | spglobalcon02 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| sptests | spheapprot | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| sptests | spinternalerror01 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 | FATAL *** |
| sptests | spinternalerror02 | PASS | EXPECTED_PASS | halted | 3 | 3.85 | 240.0 | FATAL_SOURCE_BDBUF |
| sptests | spintr_err01 | PASS | EXPECTED_PASS | halted | 3 | 0.93 | 240.0 | FATAL *** |
| sptests | spintrcritical01 | XFAIL | EXPECTED_FAIL | halted | 3 | 17.06 | 240.0 |  |
| sptests | spintrcritical02 | XFAIL | EXPECTED_FAIL | halted | 3 | 17.06 | 240.0 |  |
| sptests | spintrcritical03 | XFAIL | EXPECTED_FAIL | halted | 3 | 17.13 | 240.0 |  |
| sptests | spintrcritical04 | XFAIL | EXPECTED_FAIL | halted | 3 | 17.06 | 240.0 |  |
| sptests | spintrcritical05 | XFAIL | EXPECTED_FAIL | halted | 3 | 17.07 | 240.0 |  |
| sptests | spintrcritical08 | PASS | EXPECTED_PASS | halted | 3 | 1.89 | 240.0 |  |
| sptests | spintrcritical09 | PASS | EXPECTED_PASS | halted | 3 | 1.55 | 240.0 |  |
| sptests | spintrcritical10 | PASS | EXPECTED_PASS | halted | 3 | 1.57 | 240.0 |  |
| sptests | spintrcritical11 | PASS | EXPECTED_PASS | halted | 3 | 3.14 | 240.0 |  |
| sptests | spintrcritical12 | PASS | EXPECTED_PASS | halted | 3 | 3.13 | 240.0 |  |
| sptests | spintrcritical13 | PASS | EXPECTED_PASS | halted | 3 | 1.40 | 240.0 |  |
| sptests | spintrcritical14 | PASS | EXPECTED_PASS | halted | 3 | 1.41 | 240.0 |  |
| sptests | spintrcritical15 | PASS | EXPECTED_PASS | halted | 3 | 1.72 | 240.0 |  |
| sptests | spintrcritical16 | PASS | EXPECTED_PASS | halted | 3 | 1.38 | 240.0 |  |
| sptests | spintrcritical18 | PASS | EXPECTED_PASS | halted | 3 | 1.46 | 240.0 |  |
| sptests | spintrcritical20 | PASS | EXPECTED_PASS | halted | 3 | 1.40 | 240.0 |  |
| sptests | spintrcritical21 | PASS | EXPECTED_PASS | halted | 3 | 1.66 | 240.0 |  |
| sptests | spintrcritical22 | PASS | EXPECTED_PASS | halted | 3 | 1.58 | 240.0 |  |
| sptests | spintrcritical23 | PASS | EXPECTED_PASS | halted | 3 | 1.37 | 240.0 |  |
| sptests | spintrcritical24 | PASS | EXPECTED_PASS | halted | 3 | 2.36 | 240.0 |  |
| sptests | splinkersets01 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| sptests | spmisc01 | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| sptests | spmkdir | PASS | EXPECTED_PASS | halted | 3 | 1.22 | 240.0 |  |
| sptests | spmountmgr01 | PASS | EXPECTED_PASS | halted | 3 | 1.35 | 240.0 |  |
| sptests | spmrsp01 | PASS | EXPECTED_PASS | halted | 3 | 0.80 | 240.0 |  |
| sptests | spmsgq_err01 | PASS | EXPECTED_PASS | halted | 3 | 5.91 | 240.0 | FATAL *** |
| sptests | spmsgq_err02 | PASS | EXPECTED_PASS | halted | 3 | 2.22 | 240.0 | FATAL *** |
| sptests | spmutex01 | PASS | EXPECTED_PASS | halted | 3 | 0.81 | 240.0 |  |
| sptests | spnsext01 | PASS | EXPECTED_PASS | halted | 3 | 0.89 | 240.0 |  |
| sptests | spntp01 | PASS | EXPECTED_PASS | halted | 3 | 1.21 | 240.0 |  |
| sptests | spobjgetnext | PASS | EXPECTED_PASS | halted | 3 | 0.79 | 240.0 |  |
| sptests | sppagesize | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| sptests | sppartition_err01 | PASS | EXPECTED_PASS | halted | 3 | 1.99 | 240.0 |  |
| sptests | sppercpudata01 | PASS | EXPECTED_PASS | halted | 3 | 0.64 | 240.0 |  |
| sptests | spport_err01 | PASS | EXPECTED_PASS | halted | 3 | 1.24 | 240.0 | FATAL *** |
| sptests | sppps01 | PASS | EXPECTED_PASS | halted | 3 | 1.44 | 240.0 |  |
| sptests | spprintk | PASS | EXPECTED_PASS | halted | 3 | 2.75 | 240.0 |  |
| sptests | spprivenv01 | PASS | EXPECTED_PASS | halted | 3 | 2.23 | 240.0 |  |
| sptests | spprofiling01 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| sptests | spqreslib | PASS | EXPECTED_PASS | halted | 3 | 13.35 | 240.0 |  |
| sptests | spratemon_err01 | PASS | EXPECTED_PASS | halted | 3 | 4.18 | 240.0 | FATAL *** |
| sptests | sprbtree01 | PASS | EXPECTED_PASS | halted | 3 | 310.22 | 600.0 |  |
| sptests | spregion_err01 | PASS | EXPECTED_PASS | halted | 3 | 5.66 | 240.0 |  |
| sptests | sprmsched01 | PASS | EXPECTED_PASS | halted | 3 | 3.16 | 240.0 |  |
| sptests | sprmsched02 | PASS | EXPECTED_PASS | halted | 3 | 2.93 | 240.0 |  |
| sptests | spscheduler01 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| sptests | spsem01 | PASS | EXPECTED_PASS | halted | 3 | 1.00 | 240.0 |  |
| sptests | spsem02 | PASS | EXPECTED_PASS | halted | 3 | 1.18 | 240.0 |  |
| sptests | spsem03 | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| sptests | spsem_err01 | PASS | EXPECTED_PASS | halted | 3 | 1.83 | 240.0 | FATAL *** |
| sptests | spsem_err02 | PASS | EXPECTED_PASS | halted | 3 | 4.78 | 240.0 | FATAL *** |
| sptests | spsignal_err01 | PASS | EXPECTED_PASS | halted | 3 | 0.88 | 240.0 | FATAL *** |
| sptests | spsimplesched01 | PASS | EXPECTED_PASS | halted | 3 | 36.04 | 240.0 |  |
| sptests | spsimplesched02 | PASS | EXPECTED_PASS | halted | 3 | 1.31 | 240.0 |  |
| sptests | spsimplesched03 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| sptests | spsize | PASS | EXPECTED_PASS | halted | 3 | 1.60 | 240.0 |  |
| sptests | spstdc17 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 | FATAL *** |
| sptests | spstdthreads01 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| sptests | spstkalloc | PASS | EXPECTED_PASS | halted | 3 | 0.84 | 240.0 |  |
| sptests | spstkalloc03 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| sptests | spstkalloc04 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| sptests | spsysinit01 | PASS | EXPECTED_PASS | halted | 3 | 2.06 | 240.0 |  |
| sptests | spsyslock01 | PASS | EXPECTED_PASS | halted | 3 | 0.78 | 240.0 |  |
| sptests | sptask_err01 | PASS | EXPECTED_PASS | halted | 3 | 1.01 | 240.0 | FATAL *** |
| sptests | sptask_err02 | PASS | EXPECTED_PASS | halted | 3 | 7.24 | 240.0 | FATAL *** |
| sptests | sptask_err03 | PASS | EXPECTED_PASS | halted | 3 | 1.63 | 240.0 | FATAL *** |
| sptests | sptask_err04 | PASS | EXPECTED_PASS | halted | 3 | 1.76 | 240.0 |  |
| sptests | sptasknopreempt01 | PASS | EXPECTED_PASS | halted | 3 | 0.65 | 240.0 |  |
| sptests | spthread01 | PASS | EXPECTED_PASS | halted | 3 | 0.66 | 240.0 |  |
| sptests | spthreadlife01 | PASS | EXPECTED_PASS | halted | 3 | 0.67 | 240.0 |  |
| sptests | spthreadq01 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| sptests | sptimecounter01 | PASS | EXPECTED_PASS | halted | 3 | 0.61 | 240.0 |  |
| sptests | sptimecounter02 | PASS | EXPECTED_PASS | halted | 3 | 2.89 | 240.0 |  |
| sptests | sptimecounter03 | PASS | EXPECTED_PASS | halted | 3 | 10.65 | 240.0 |  |
| sptests | sptimecounter04 | PASS | EXPECTED_PASS | halted | 3 | 2.64 | 240.0 |  |
| sptests | sptimer_err01 | PASS | EXPECTED_PASS | halted | 3 | 1.81 | 240.0 |  |
| sptests | sptimer_err02 | PASS | EXPECTED_PASS | halted | 3 | 1.60 | 240.0 |  |
| sptests | sptimerserver01 | PASS | EXPECTED_PASS | halted | 3 | 1.75 | 240.0 |  |
| sptests | sptimespec01 | PASS | EXPECTED_PASS | halted | 3 | 1.08 | 240.0 |  |
| sptests | sptls01 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| sptests | sptls02 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| sptests | sptls03 | PASS | EXPECTED_PASS | halted | 3 | 0.62 | 240.0 |  |
| sptests | sptls04 | PASS | EXPECTED_PASS | halted | 3 | 0.62 | 240.0 |  |
| sptests | sptree01 | PASS | EXPECTED_PASS | halted | 3 | 0.63 | 240.0 |  |
| sptests | spunlimited01 | PASS | EXPECTED_PASS | halted | 3 | 1.26 | 240.0 |  |
| sptests | spversion01 | PASS | EXPECTED_PASS | halted | 3 | 0.82 | 240.0 |  |
| sptests | spwatchdog | PASS | EXPECTED_PASS | halted | 3 | 5.18 | 240.0 |  |
| sptests | spwkspace | PASS | EXPECTED_PASS | halted | 3 | 1.01 | 240.0 |  |
| tmtests | tm01 | PASS | EXPECTED_PASS | halted | 3 | 0.86 | 240.0 |  |
| tmtests | tm02 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| tmtests | tm03 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| tmtests | tm04 | PASS | EXPECTED_PASS | halted | 3 | 1.20 | 240.0 |  |
| tmtests | tm05 | PASS | EXPECTED_PASS | halted | 3 | 0.73 | 240.0 |  |
| tmtests | tm06 | PASS | EXPECTED_PASS | halted | 3 | 0.82 | 240.0 |  |
| tmtests | tm07 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| tmtests | tm08 | PASS | EXPECTED_PASS | halted | 3 | 1.00 | 240.0 |  |
| tmtests | tm09 | PASS | EXPECTED_PASS | halted | 3 | 0.98 | 240.0 |  |
| tmtests | tm10 | PASS | EXPECTED_PASS | halted | 3 | 0.76 | 240.0 |  |
| tmtests | tm11 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| tmtests | tm12 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| tmtests | tm13 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| tmtests | tm14 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| tmtests | tm15 | PASS | EXPECTED_PASS | halted | 3 | 0.93 | 240.0 |  |
| tmtests | tm16 | PASS | EXPECTED_PASS | halted | 3 | 0.70 | 240.0 |  |
| tmtests | tm17 | PASS | EXPECTED_PASS | halted | 3 | 0.69 | 240.0 |  |
| tmtests | tm18 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| tmtests | tm19 | PASS | EXPECTED_PASS | halted | 3 | 0.89 | 240.0 |  |
| tmtests | tm20 | PASS | EXPECTED_PASS | halted | 3 | 1.50 | 240.0 |  |
| tmtests | tm21 | PASS | EXPECTED_PASS | halted | 3 | 0.97 | 240.0 |  |
| tmtests | tm22 | PASS | EXPECTED_PASS | halted | 3 | 0.85 | 240.0 |  |
| tmtests | tm23 | PASS | EXPECTED_PASS | halted | 3 | 1.08 | 240.0 |  |
| tmtests | tm24 | PASS | EXPECTED_PASS | halted | 3 | 0.75 | 240.0 |  |
| tmtests | tm25 | PASS | EXPECTED_PASS | halted | 3 | 0.68 | 240.0 |  |
| tmtests | tm26 | PASS | EXPECTED_PASS | halted | 3 | 1.65 | 240.0 |  |
| tmtests | tm27 | PASS | EXPECTED_PASS | halted | 3 | 0.91 | 240.0 |  |
| tmtests | tm28 | PASS | EXPECTED_PASS | halted | 3 | 0.81 | 240.0 |  |
| tmtests | tm29 | PASS | EXPECTED_PASS | halted | 3 | 1.01 | 240.0 |  |
| tmtests | tm30 | PASS | EXPECTED_PASS | halted | 3 | 0.75 | 240.0 |  |
| tmtests | tm31 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| tmtests | tm32 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| tmtests | tm33 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| tmtests | tm34 | PASS | EXPECTED_PASS | halted | 3 | 0.71 | 240.0 |  |
| tmtests | tm35 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| tmtests | tm36 | PASS | EXPECTED_PASS | halted | 3 | 0.72 | 240.0 |  |
| tmtests | tmcontext01 | PASS | EXPECTED_PASS | halted | 3 | 2.36 | 240.0 |  |
| tmtests | tmfine01 | PASS | EXPECTED_PASS | halted | 3 | 14.35 | 240.0 |  |
| tmtests | tmonetoone | PASS | EXPECTED_PASS | halted | 3 | 5.92 | 240.0 |  |
| tmtests | tmtimer01 | PASS | EXPECTED_PASS | halted | 3 | 6.21 | 240.0 |  |
| validation | ts-fatal-idle-thread-create-failed | PASS | EXPECTED_PASS | halted | 3 | 1.30 | 240.0 | FatalIdleThreadCreateFailed *** |
| validation | ts-fatal-idle-thread-stack-too-small | PASS | EXPECTED_PASS | halted | 3 | 1.30 | 240.0 | FatalIdleThreadStackTooSmall *** |
| validation | ts-fatal-init-task-construct-failed | PASS | EXPECTED_PASS | halted | 3 | 1.34 | 240.0 | FatalInitTaskConstructFailed *** |
| validation | ts-fatal-too-large-tls-size | PASS | EXPECTED_PASS | halted | 3 | 1.23 | 240.0 | FatalTooLargeTlsSize *** |
| validation | ts-validation-io-kernel | PASS | EXPECTED_PASS | halted | 3 | 1.20 | 240.0 |  |
| validation | ts-validation-tls-1 | PASS | EXPECTED_PASS | halted | 3 | 1.37 | 240.0 |  |
