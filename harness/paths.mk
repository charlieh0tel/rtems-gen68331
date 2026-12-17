# Where things are, for the harness's Makefiles; run-tests.py has the
# same defaults.  Each can be set in the environment or on make's
# command line.
ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)
# The m68k-rtems6 toolchain's prefix.
RTEMS_TOOLCHAIN ?= $(ROOT)/toolchain
# The RTEMS source tree, and its gen68331 build.
RTEMS_SOURCE ?= $(ROOT)/rtems
RTEMS_BUILD ?= $(RTEMS_SOURCE)/build/m68k/gen68331

RTEMS_CC := $(RTEMS_TOOLCHAIN)/bin/m68k-rtems6-gcc
RTEMS_OBJCOPY := $(RTEMS_TOOLCHAIN)/bin/m68k-rtems6-objcopy
