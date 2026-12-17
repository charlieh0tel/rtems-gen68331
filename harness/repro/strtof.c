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

/* stringto01's overflow case, alone: strtof and strtod of a number far
 * beyond the float and double range, with errno and the result's bits. */
#include <errno.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <rtems.h>

static const char too_large[] = "9.87654321123456789123456789E10240";

static rtems_task Init(rtems_task_argument arg)
{
  char *end;
  float f;
  double d;
  unsigned int fb;
  unsigned long long db;

  (void) arg;
  errno = 0;
  d = strtod(too_large, &end);
  memcpy(&db, &d, sizeof(db));
  printf("strtod: bits %08x%08x errno %d end+%d isinf %d\n",
    (unsigned) (db >> 32), (unsigned) db, errno, (int) (end - too_large), isinf(d));
  errno = 0;
  f = strtof(too_large, &end);
  memcpy(&fb, &f, sizeof(fb));
  printf("strtof: bits %08x errno %d end+%d isinf %d\n",
    fb, errno, (int) (end - too_large), isinf(f));
  errno = 0;
  f = strtof("1e39", &end);
  memcpy(&fb, &f, sizeof(fb));
  printf("strtof 1e39: bits %08x errno %d\n", fb, errno);
  errno = 0;
  d = strtod("1e309", &end);
  memcpy(&db, &d, sizeof(db));
  printf("strtod 1e309: bits %08x%08x errno %d\n", (unsigned) (db >> 32), (unsigned) db, errno);
  exit(0);
}

#define CONFIGURE_APPLICATION_NEEDS_CLOCK_DRIVER
#define CONFIGURE_APPLICATION_NEEDS_SIMPLE_CONSOLE_DRIVER
#define CONFIGURE_MAXIMUM_TASKS 1
#define CONFIGURE_RTEMS_INIT_TASKS_TABLE
#define CONFIGURE_INIT
#include <rtems/confdefs.h>
