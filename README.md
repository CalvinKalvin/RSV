# RSV

This is an Safety Verification project for the RooooooBooooooo

Source Tree:
RSV/
├── .github/
│   └── workflows/
│       └── ci.yml                  # Automated CI pipeline and quality gates
├── Doc/
│   ├── risk_assessments/           # Hazard analysis documents (HAZ-xxx)
│   ├── safety_requirements/        # Safety functions and requirements (SF-xxx, REQ-xxx)
│   └── detailed_design/            # Detailed design specs and input ranges (DD-xxx)
├── Src/                            # C11 production source and header files
├── Tests/                          # Unit and boundary-value analysis (BVA) tests
├── Tools/
│   └── generate_traceability.py    # Bi-directional traceability & gap checker
├── Reports/                        # Generated HTML and text verification outputs
│   ├── html_report/
│   │   └── index.html              # gcovr line & branch coverage report
│   ├── misra_report/
│   │   └── cppcheck_all.txt        # Cppcheck & MISRA static analysis output
│   └── traceability_report/
│       └── traceability.html       # Interactive traceability matrix & gap analysis
└── Makefile                        # Build, test, analysis, and report targets


## Quick Start (Local Development)

### Prerequisites
- `gcc` or `clang` (with C11 support)
- `make`
- `cppcheck` (configured with MISRA C rules/addon)
- `gcovr`
- `python3` (3.9+)


