#ifndef SAFETY_H
#define SAFETY_H

#include <stdbool.h>
#include <stdint.h>

#define SAFE_SPEED_LIMIT_MM_S 250

bool safety_estop_stop(bool estop_pressed);                  /* DD-01 (SR-01) */
bool safety_speed_stop(bool near_person, int32_t speed_mm_s); /* DD-02 (SR-02) */

#endif /* SAFETY_H */
