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
* **DD-01 (E-stop check — `SR-01`):** iInputs E-Stop Pressed. Output: `STOP` (`false` when pressed or before manual reset).
* **DD-02 (Speed check — `SR-02`):** Inputs `near_person` (`true`/`false`), `speed_mm_s` > 250mms. Output: `STOP`