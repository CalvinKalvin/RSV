#include "safety.h"

bool safety_estop_stop(bool estop_pressed)
{
    return estop_pressed;
}

bool safety_speed_stop(bool near_person, int32_t speed_mm_s)
{
    return near_person && (speed_mm_s > SAFE_SPEED_LIMIT_MM_S);
}

safety_state_t safety_init(void)
{
    return SAFETY_STATE_STOPPED;
}

safety_state_t safety_step(safety_state_t current, bool estop_pressed, bool near_person,
                           int32_t speed_mm_s, bool reset_request)
{
    safety_state_t next = SAFETY_STATE_STOPPED;
    const bool stop_needed = safety_estop_stop(estop_pressed) ||
                             safety_speed_stop(near_person, speed_mm_s);

    switch (current)
    {
    case SAFETY_STATE_RUNNING:
        next = stop_needed ? SAFETY_STATE_STOPPED : SAFETY_STATE_RUNNING;
        break;

    case SAFETY_STATE_STOPPED:
        next = (reset_request && !stop_needed) ? SAFETY_STATE_RUNNING
                                               : SAFETY_STATE_STOPPED;
        break;

    default:
        next = SAFETY_STATE_STOPPED;
        break;
    }

    return next;
}