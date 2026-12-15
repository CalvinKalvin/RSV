# Safety Requirements (Phase 2)

## 1. Definitions & Safe State
* **Safe State (`SAFE_STOP`):** robot motion is stopped.
* **Safe Speed Limit:** `250 mm/s` when a person or operator is working close to the robot .

---

## 2. Software Safety Requirements

| **SR-01** |  When either E-stop is pressed the controller shall enter `STOP`.

| **SR-02** |  When `near_person == true` and measured robot speed (`speed_mm_s`) exceeds `250 mm/s`, the controller `STOP`
