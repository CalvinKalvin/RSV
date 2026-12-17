# Risk Assessements

#System Defintion:
## 1. System Definition
* System: Emergency Stop (E-stop) push button, safe speed monitoring and latched stop with manual reset.
* Intended Use:  Automated pick-and-place and light assembly tasks.
* Users / Persons at Risk:  Machine operators loading/unloading parts, maintenance technicians, and nearby line workers.

---

## 2. Hazard Identification & Risk Graph (ISO 13849-1)
H - Hazard 
S - Severity of Injury
F - Frequency or exposure time
P - Possibility of avoiding harm

**H-01:**E-stop is Pressed

 **S2:** Impact can cause  to the severe injury
 **F1:**  Enter the hazard zone only occasionally.
 **P1:** Avoiding harm is possible.
 
 Path `S2 -> F1 -> P2  
 Performances Level :  PL D
SIL : 2 
 
**H-02:** The robot arm moves at full production speed while an operator or technician is working close to the arm. 

**S2:** High-speed movement, causes serious injury. 
**F2:** Close-proximity inspection occur frequently during shifts. 
**P1:** the operator can step back or react in time. 

Path `S2 -> F2 -> P1` 

Performances Level :  PL D
SIL : 2 .

**H-03:** The robot restarts on its own after a stop while an operator or technician is still in the hazard zone. 

**S2:** Unexpected movement, causes serious injury. 
**F1:** Restart after a stop happens only occasionally. 
**P2:** the operator does not expect the movement, avoiding harm is scarcely possible. 

Path `S2 -> F1 -> P2` 

Performances Level :  PL D
SIL : 2 .

