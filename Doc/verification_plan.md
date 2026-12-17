# Verification Plan: Safety Logic

## 1. Scope
This verification plan covers the C11 safety logic module (E-stop check, speed check and latched stop state machine).
* **Test Tags:** Every test in `Tests/test_s.c` is labeled with `@test <ID>`, `@req <SR-xx>`, and `@dd <DD-xx>` for direct traceability.

## 2. Verification Methods
* **Requirements-Based Testing:** Verify positive and negative functional cases 
* **Boundary Value Analysis (BVA):** Test exact boundaries and adjacent points:
* **Static Analysis:** Run compiler warnings and Cppcheck with the MISRA C:2012 addon 
* **Code & Document Reviews:** Peer/self-review, requirements ,traceability and coding rules.

## 4. Coverage Targets
* **Statement Coverage:** minimum 80 % (enforced in CI)
* **Branch Coverage:** minimum 80 % (enforced in CI)
* **MC/DC (Modified Condition/Decision Coverage):** measured with gcc-14 `-fcondition-coverage`, reported only

## 5. Tools & Classification
| **GCC** | C compiler used to build safety sources and tests with strict C11 warning-as-error checks. |
| **Cppcheck** | Static analysis with the MISRA C:2012 addon. |
| **gcovr** | Line and branch coverage report and coverage threshold check. |
| **generate_traceability.py** | Traceability matrix and gap check. |


## 6. Pass / Fail Criteria
A verification run **passes**:
1. All requirements-based, BVA, and robustness tests pass 
2. Compilation succeeds with zero warnings and zero errors.
3. static analysis succeeds
4. coverage succeeds 
5. Review checklist items are resolved with no open blocking findings.
verification status as **FAIL** if the above things failed.

## 7. Evidence & Storage
Artifacts produced during verification are stored under the `Reports/` directory and linked to the commit/release tag:
* **Build & Test Logs:** GitHub Actions job log .
* **Static Analysis Report:** `Reports/misra_report/cppcheck_all.txt`.
* **Coverage Reports:** `Reports/html_report/`.
* **Traceability Report:** `Reports/traceability_report/traceability.html`.
* **Review Records:** Pull request / commit review notes referencing.

## 8. Regression Strategy
* Every push and pull request to the repository triggers **GitHub Actions** automatically.
