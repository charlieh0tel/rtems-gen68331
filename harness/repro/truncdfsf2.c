/* (float) of doubles in and beyond float's range: libgcc's
 * __truncdfsf2 (lb1sf68.S for the cpu32 multilib). */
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
