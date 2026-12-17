/*
 * SCI receive through the termios console: echoes each line read from
 * stdin as "got: [line]" until "quit".  Interrupt-driven or polled as
 * the BSP's GEN68331_CONSOLE_POLLED says.  Lines starting with '#'
 * are padding sent while the board boots, and get no reply: the polled
 * console writes busily, and the SCI's one receive buffer would overrun
 * meanwhile.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <rtems.h>
#include <rtems/test-info.h>

const char rtems_test_name[] = "SCI RX";

static rtems_task Init(rtems_task_argument arg)
{
  char line[128];

  (void) arg;
  rtems_test_begin(rtems_test_name, RTEMS_TEST_STATE_PASS);
  printf("ready\n");
  while (fgets(line, sizeof(line), stdin) != NULL) {
    line[strcspn(line, "\n")] = '\0';
    if (strcmp(line, "quit") == 0) {
      break;
    }
    if (line[0] != '#') {
      printf("got: [%s]\n", line);
    }
  }
  fflush(stdout);
  rtems_test_end(rtems_test_name);
  exit(0);
}

#define CONFIGURE_APPLICATION_NEEDS_CLOCK_DRIVER
#define CONFIGURE_APPLICATION_NEEDS_CONSOLE_DRIVER
#define CONFIGURE_MAXIMUM_TASKS 1
#define CONFIGURE_RTEMS_INIT_TASKS_TABLE
#define CONFIGURE_INIT
#include <rtems/confdefs.h>
