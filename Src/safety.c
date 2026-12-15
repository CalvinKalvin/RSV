#include "safety.h"
#include <stddef.h>

/* DD-01: SR-01 - E-stop pressed -> stop (returns true) */
bool safety_estop_stop(bool estop_pressed)
{
    return estop_pressed;
}

/* DD-02: SR-02 - Person near and speed > 250 mm/s -> stop (returns true) */
bool safety_speed_stop(bool near_person, int32_t speed_mm_s)
{
    return near_person && (speed_mm_s > SAFE_SPEED_LIMIT_MM_S);
}

