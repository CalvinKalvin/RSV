# Safety Requirements (Phase 2)

## 1. Definitions & Safe State
* **Safe State (`SAFETY_STATE_STOPPED`):** robot motion is stopped.
* **Normal State (`SAFETY_STATE_RUNNING`):** robot motion is allowed.
* **Safe Speed Limit:** `250 mm/s` when a person or operator is working close to the robot .

---

## 2. Software Safety Requirements

| **SR-01** |  When either E-stop is pressed the controller shall enter `STOP`.

| **SR-02** |  When `near_person == true` and measured robot speed (`speed_mm_s`) exceeds `250 mm/s`, the controller `STOP`

| **SR-03** |  After power-up and after every stop the controller shall stay in `STOP`. It shall go back to `RUNNING` only when a manual reset is given and no stop condition (SR-01, SR-02) is active.
