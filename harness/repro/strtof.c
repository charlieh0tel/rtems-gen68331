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
