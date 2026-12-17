#ifndef SAFETY_H
#define SAFETY_H

#include <stdbool.h>
#include <stdint.h>

#define SAFE_SPEED_LIMIT_MM_S 250

typedef enum
{
    SAFETY_STATE_STOPPED = 0,
    SAFETY_STATE_RUNNING = 1
} safety_state_t;

bool safety_estop_stop(bool estop_pressed);
bool safety_speed_stop(bool near_person, int32_t speed_mm_s);

safety_state_t safety_init(void);
safety_state_t safety_step(safety_state_t current, bool estop_pressed, bool near_person,
                           int32_t speed_mm_s, bool reset_request);

#endif