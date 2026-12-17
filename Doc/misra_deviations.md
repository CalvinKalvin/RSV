# MISRA C:2012 Deviations

External linkage on safety functions for unit testing
- **Rule / Check ID:** MISRA C:2012 Rule 8.7 (Advisory) / `[misra-c2012-8.7]`
- **Location:** `Src/safety.c:3` (`safety_estop_stop`), `Src/safety.c:8` (`safety_speed_stop`), `Src/safety.c:13` (`safety_init`), `Src/safety.c:18` (`safety_step`)
- **Reason:** All four functions are called directly by unit tests in `Tests/test_s.c` to verify e-stop, speed-limit stop and state machine behavior. Making them `static` would prevent linking against the test suite.
- **Risk:** Because these functions are visible to other .c files rather than restricted to Src/safety.c, another module could call them directly by mistake or a name collision could happen if another function uses the same name.
- **How Risk Is Controlled:** Functions use a clear `safety_` prefix, have matching prototypes in `Src/safety.h`, are checked with `-Wall -Wextra` and Cppcheck, and are tested in `Tests/test_s.c`.
