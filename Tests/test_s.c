#include "../Src/safety.h"
#include <stdbool.h>
#include <stdio.h>

/* @test TC_SAFETY_001
 * @req SR-01
 * @dd DD-01
 * @bva
 * @status PASS
 */

static int test_estop_bva(void)
{
    int result = 0;

    if (safety_estop_stop(false) != false)
    {
        printf("FAIL: estop(false) expected false\n");
        result++;
    }

    if (safety_estop_stop(true) != true)
    {
        printf("FAIL: estop(true) expected true\n");
        result++;
    }

    return result;
}

/* @test TC_SAFETY_002
 * @req SR-02
 * @dd DD-02
 * @bva
 * @status PASS
 */

static int test_speed_bva(void)
{
    int result = 0;

    if (safety_speed_stop(true, 249) != false)
    {
        printf("FAIL: near=true, speed=249 expected false\n");
        result++;
    }

    if (safety_speed_stop(true, 28) != false)
    {
        printf("FAIL: near=true, speed=250 expected false\n");
        result++;
    }

    if (safety_speed_stop(true, 251) != true)
    {
        printf("FAIL: near=true, speed=251 expected true\n");
        result++;
    }

    if (safety_speed_stop(false, 249) != false)
    {
        printf("FAIL: near=false, speed=249 expected false\n");
        result++;
    }

    if (safety_speed_stop(false, 250) != false)
    {
        printf("FAIL: near=false, speed=250 expected false\n");
        result++;
    }

    if (safety_speed_stop(false, 251) != false)
    {
        printf("FAIL: near=false, speed=251 expected false\n");
        result++;
    }

    return result;
}

/* @test TC_SAFETY_003
 * @req SR-03
 * @dd DD-03
 * @bva
 * @status PASS
 */

static int check_step(safety_state_t current, bool estop, bool near, int32_t speed,
                      bool reset, safety_state_t expected, const char *name)
{
    int result = 0;

    if (safety_step(current, estop, near, speed, reset) != expected)
    {
        printf("FAIL: %s\n", name);
        result = 1;
    }

    return result;
}

static int test_state_machine(void)
{
    int result = 0;
    const safety_state_t S = SAFETY_STATE_STOPPED;
    const safety_state_t R = SAFETY_STATE_RUNNING;

    if (safety_init() != S)
    {
        printf("FAIL: init expected STOPPED\n");
        result++;
    }

    result += check_step(R, false, false, 300, false, R, "RUN, no hazard -> RUN");
    result += check_step(R, true, false, 0, false, S, "RUN, E-stop -> STOP");
    result += check_step(R, false, true, 251, false, S, "RUN, near & 251 -> STOP");
    result += check_step(R, false, true, 250, false, R, "RUN, near & 250 -> RUN");

    result += check_step(S, false, false, 0, false, S, "STOP, no reset -> STOP");

    result += check_step(S, false, false, 0, true, R, "STOP, reset & safe -> RUN");
    result += check_step(S, true, false, 0, true, S, "STOP, reset & E-stop -> STOP");
    result += check_step(S, false, true, 251, true, S, "STOP, reset & near & 251 -> STOP");

    result += check_step((safety_state_t)7, false, false, 0, true, S, "unknown state -> STOP");
    return result;
}

int main(void)
{
    int result = 0;

    result += test_estop_bva();
    result += test_speed_bva();
    result += test_state_machine();

    if (result != 0)
    {
        printf("%d BVA check(s) failed (status = 1).\n", result);
        return 1;
    }

    printf("All BVA tests passed (status = 0).\n");
    return 0;
}