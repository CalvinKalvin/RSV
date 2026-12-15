#include "../Src/safety.h"
#include <stdbool.h>
#include <stdio.h>

/* @test TC_SAFETY_001
 * @req REQ-001
 * @dd DD-001
 * @bva
 * @status PASS
 */

static int test_estop_bva(void)
{
    int result = 0;

    /* SR-01 / DD-01: E-stop boolean boundaries */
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

static int test_speed_bva(void)
{
    int result = 0;

    /* SR-02 / DD-02: Speed limit boundary = 250 mm/s (stop when near_person && speed > 250) */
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

int main(void)
{
    int result = 0;

    result += test_estop_bva();
    result += test_speed_bva();

    if (result != 0)
    {
        printf("%d BVA check(s) failed (status = 1).\n", result);
        return 1;
    }

    printf("All BVA tests passed (status = 0).\n");
    return 0;
}
