# Verification Plan: Safety Logic

## 1. Scope
This verification plan covers the stateless C11 safety logic module.
* **Test Tags:** Every test in `tests/test_safety.c` is labeled with `@test <ID>`, `@req <SR-xx>`, and `@dd <DD-xx>` for direct traceability.

## 2. Verification Methods
* **Requirements-Based Testing:** Verify positive and negative functional cases 
* **Boundary Value Analysis (BVA):** Test exact boundaries and adjacent points:
* **Static Analysis:** Run compiler warnings 
* **Code & Document Reviews:** Peer/self-review, requirements ,traceability and coding rules.

## 4. Coverage Targets
* **Statement Coverage:** 
* **Branch Coverage:** 
* **MC/DC (Modified Condition/Decision Coverage):**

## 5. Tools & Classification
| **GCC** | C compiler used to build safety sources and tests with strict C11 warning-as-error checks. |


## 6. Pass / Fail Criteria
A verification run **passes**:
1. All requirements-based, BVA, and robustness tests pass 
2. Compilation succeeds with zero warnings and zero errors.
3. static analysis succeeds
4. coverage succeeds 
5. Review checklist items are resolved with no open blocking findings.
verification status as **FAIL** if the above things failed.

## 7. Evidence & Storage
Artifacts produced during verification are stored under a dedicated `artifacts/` directory and linked to the commit/release tag:
* **Build & Test Logs:** `artifacts/logs/build_and_test.log` .
* **Static Analysis Report:** `artifacts/reports/cppcheck_report.txt`.
* **Coverage Reports:** `artifacts/coverage/`.
* **Review Records:** Pull request / commit review notes referencing.

## 8. Regression Strategy
* Every push and pull request to the repository triggers **GitHub Actions** automatically.
