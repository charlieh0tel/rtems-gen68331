/* SPDX-License-Identifier: BSD-2-Clause */

/*
 * Copyright (C) 2026 Christopher Hoover
 *
 * Redistribution and use in source and binary forms, with or without
 * modification, are permitted provided that the following conditions
 * are met:
 * 1. Redistributions of source code must retain the above copyright
 *    notice, this list of conditions and the following disclaimer.
 * 2. Redistributions in binary form must reproduce the above copyright
 *    notice, this list of conditions and the following disclaimer in the
 *    documentation and/or other materials provided with the distribution.
 *
 * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
 * AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
 * IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
 * ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
 * LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
 * CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
 * SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
 * INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
 * CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
 * ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
 * POSSIBILITY OF SUCH DAMAGE.
 */

/* (float) of doubles in and beyond float's range: libgcc's
 * __truncdfsf2 (fpgnulib.c for the cpu32 multilib). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <rtems.h>

static const unsigned long long inputs[] = {
  0x3ff8000000000000ULL, /* 1.5 */
  0x47e0000000000000ULL, /* 2^127 */
  0x47efffffe0000000ULL, /* FLT_MAX */
  0x47f0000000000000ULL, /* 2^128: overflow */
  0x4812000000000000ULL, /* ~1e39 */
  0x7fefffffffffffffULL, /* DBL_MAX */
  0x7ff0000000000000ULL, /* inf */
  0xfff0000000000000ULL, /* -inf */
  0x3690000000000000ULL, /* 2^-150: underflow */
};

static rtems_task Init(rtems_task_argument arg)
{
  size_t i;

  (void) arg;
  for (i = 0; i < sizeof(inputs) / sizeof(inputs[0]); ++i) {
    volatile double d;
    float f;
    unsigned int fb;

    memcpy((void *) &d, &inputs[i], sizeof(d));
    f = (float) d;
    memcpy(&fb, &f, sizeof(fb));
    printf("%08x%08x -> %08x\n", (unsigned) (inputs[i] >> 32),
      (unsigned) inputs[i], fb);
  }
  exit(0);
}

#define CONFIGURE_APPLICATION_NEEDS_CLOCK_DRIVER
#define CONFIGURE_APPLICATION_NEEDS_SIMPLE_CONSOLE_DRIVER
#define CONFIGURE_MAXIMUM_TASKS 1
#define CONFIGURE_RTEMS_INIT_TASKS_TABLE
#define CONFIGURE_INIT
#include <rtems/confdefs.h>
