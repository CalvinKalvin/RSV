# Detailed Design (Phase 3)

* All inputs are passed explicitly into safety functions.
* Safe output state `STOPPED`.

+-----------------------------------+       +-----------------------------------+
|           E-STOP PRESSED          |       |  PERSON NEAR & SPEED > 250 mm/s   |
+-----------------+-----------------+       +-----------------+-----------------+
                  |                                           |
                  v                                           v
+-------------------------------------------------------------------------------+
|                     STOPPED                   |
|        Robot stops; no auto-restart until safe + manual reset is given.       |
+-------------------------------------------------------------------------------+

## Design Elements
* **DD-01 (E-stop check — `SR-01`):** iInputs E-Stop Pressed. Output: `STOP` (`true` when pressed).
* **DD-02 (Speed check — `SR-02`):** Inputs `near_person` (`true`/`false`), `speed_mm_s` > 250mms. Output: `STOP`
* **DD-03 (State machine — `SR-03`):** Inputs current state (`STOPPED`/`RUNNING`), E-stop, `near_person`, `speed_mm_s`, `reset_request`. Start state after power-up is `STOPPED` (`safety_init()`). `RUNNING` -> `STOPPED` when DD-01 or DD-02 gives `STOP`. `STOPPED` -> `RUNNING` only when `reset_request` is `true` and DD-01 and DD-02 give no `STOP`. Unknown state -> `STOPPED`. Output: next state (`safety_step()`).