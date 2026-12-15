#!/usr/bin/env python3
"""Generate traceability matrix and run gap checks for Phase 9."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
import html as html_lib

@dataclass
class Requirement:
    req_id: str
    hazard: str = "TBD"
    safety_function: str = "TBD"
    design_ids: list[str] = field(default_factory=list)


@dataclass
class DesignElement:
    dd_id: str
    input_range: str = ""


@dataclass
class TestCase:
    test_id: str
    reqs: list[str] = field(default_factory=list)
    dds: list[str] = field(default_factory=list)
    has_bva: bool = False
    result: str = "NOT_RUN"
    source_file: str = ""


ID_PATTERN = re.compile(r"\b(?:HAZ|SF|REQ|DD|TC)-[A-Za-z0-9_-]+\b")
RANGE_PATTERN = re.compile(r"(?:\[[^\]]+\]|\([^)]+\)|-?\d+\s*(?:\.\.|to|-)\s*-?\d+)", re.IGNORECASE)


def parse_markdown_tables(doc_dir: Path) -> tuple[dict[str, Requirement], dict[str, DesignElement]]:
    """Extract requirement and design element rows from Markdown tables in Doc/."""
    reqs: dict[str, Requirement] = {}
    designs: dict[str, DesignElement] = {}

    if not doc_dir.exists():
        return reqs, designs

    for md_file in sorted(doc_dir.rglob("*.md")):
        for line in md_file.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if not cells or all(set(c) <= set("-: ") for c in cells):
                continue

            row_text = " | ".join(cells)
            found_ids = ID_PATTERN.findall(row_text)

            req_ids = [i for i in found_ids if i.startswith("REQ-")]
            dd_ids = [i for i in found_ids if i.startswith("DD-")]
            haz_ids = [i for i in found_ids if i.startswith("HAZ-")]
            sf_ids = [i for i in found_ids if i.startswith("SF-")]

            for rid in req_ids:
                r = reqs.setdefault(rid, Requirement(req_id=rid))
                if haz_ids and r.hazard == "TBD":
                    r.hazard = ", ".join(haz_ids)
                if sf_ids and r.safety_function == "TBD":
                    r.safety_function = ", ".join(sf_ids)
                for did in dd_ids:
                    if did not in r.design_ids:
                        r.design_ids.append(did)

            for did in dd_ids:
                d = designs.setdefault(did, DesignElement(dd_id=did))
                # Look for an explicit input range in table cells (excluding the ID cell itself)
                for cell in cells:
                    if did in cell:
                        continue
                    if RANGE_PATTERN.search(cell) or "range" in cell.lower():
                        if not d.input_range:
                            d.input_range = cell

    return reqs, designs


def parse_tests(test_dir: Path) -> list[TestCase]:
    """Extract @test, @req, @dd, and @bva tags from test source files."""
    tests: list[TestCase] = []
    if not test_dir.exists():
        return tests

    for src_file in sorted(test_dir.rglob("*")):
        if src_file.suffix not in {".c", ".h", ".py"}:
            continue

        current: TestCase | None = None
        for line in src_file.read_text(encoding="utf-8").splitlines():
            test_match = re.search(r"@test\s+([A-Za-z0-9_.-]+)", line)
            if test_match:
                current = TestCase(
                    test_id=test_match.group(1),
                    source_file=str(src_file),
                )
                tests.append(current)

            if current is None:
                continue

            for req_match in re.finditer(r"@req\s+([A-Za-z0-9_.-]+)", line):
                req_id = req_match.group(1)
                if req_id not in current.reqs:
                    current.reqs.append(req_id)

            for dd_match in re.finditer(r"@dd\s+([A-Za-z0-9_.-]+)", line):
                dd_id = dd_match.group(1)
                if dd_id not in current.dds:
                    current.dds.append(dd_id)

            if re.search(r"@bva\b", line, re.IGNORECASE) or "bva" in current.test_id.lower():
                current.has_bva = True

            status_match = re.search(r"@status\s+(PASS|FAIL|SKIP)", line, re.IGNORECASE)
            if status_match:
                current.result = status_match.group(1).upper()

    return tests

    out_path.write_text("\n".join(lines), encoding="utf-8")


def write_traceability_html(
    out_path: Path,
    reqs: dict[str, Requirement],
    designs: dict[str, DesignElement],
    tests: list[TestCase],
    reqs_no_test: list[str],
    designs_no_bva: list[str],
    tests_no_req: list[str],
) -> None:
    """Write a self-contained HTML traceability report."""
    out_path.parent.mkdir(parents=True, exist_ok=True)

    tests_by_req: dict[str, list[TestCase]] = {}
    for tc in tests:
        for rid in tc.reqs:
            tests_by_req.setdefault(rid, []).append(tc)

    rows_html: list[str] = []
    for rid in sorted(reqs):
        req = reqs[rid]
        matched_tests = tests_by_req.get(rid, [])
        test_names = ", ".join(t.test_id for t in matched_tests) if matched_tests else "NONE"
        result_text = (
            ", ".join(sorted({t.result for t in matched_tests})) if matched_tests else "NO_TEST"
        )
        has_gap = rid in reqs_no_test or any(d in designs_no_bva for d in req.design_ids)
        badge_cls = "gap" if has_gap else "ok"

        dd_list = list(req.design_ids)
        for tc in matched_tests:
            for did in tc.dds:
                if did not in dd_list:
                    dd_list.append(did)
        dd_str = ", ".join(dd_list) if dd_list else "NONE"

        rows_html.append(
            f'<tr data-gap="{"yes" if has_gap else "no"}">'
            f"<td>{html_lib.escape(req.hazard)}</td>"
            f"<td>{html_lib.escape(req.safety_function)}</td>"
            f"<td><strong>{html_lib.escape(rid)}</strong></td>"
            f"<td>{html_lib.escape(dd_str)}</td>"
            f"<td>{html_lib.escape(test_names)}</td>"
            f'<td><span class="badge {badge_cls}">{html_lib.escape(result_text)}</span></td>'
            f"</tr>"
        )

    known_reqs = set(reqs.keys())
    for tc in tests:
        if not any(r in known_reqs for r in tc.reqs):
            dd_str = ", ".join(tc.dds) if tc.dds else "NONE"
            req_str = ", ".join(tc.reqs) if tc.reqs else "NONE"
            rows_html.append(
                f'<tr data-gap="yes">'
                f"<td>TBD</td>"
                f"<td>TBD</td>"
                f"<td>{html_lib.escape(req_str)}</td>"
                f"<td>{html_lib.escape(dd_str)}</td>"
                f"<td>{html_lib.escape(tc.test_id)}</td>"
                f'<td><span class="badge gap">{html_lib.escape(tc.result)}</span></td>'
                f"</tr>"
            )

    gap_items = [
        ("Requirements with no test", reqs_no_test),
        ("Design elements with input range but no BVA test", designs_no_bva),
        ("Tests with no requirement", tests_no_req),
    ]
    gap_cards = "".join(
        f'<div class="gap-box"><h3>{html_lib.escape(title)}</h3>'
        f'<p>{html_lib.escape(", ".join(items) if items else "None")}</p></div>'
        for title, items in gap_items
    )

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Traceability Matrix</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; margin: 2rem; color: #1f2937; }}
  h1 {{ margin-top: 0; }}
  .controls {{ margin-bottom: 1rem; }}
  button {{ padding: 0.4rem 0.8rem; margin-right: 0.5rem; cursor: pointer; }}
  table {{ width: 100%; border-collapse: collapse; margin-bottom: 2rem; }}
  th, td {{ border: 1px solid #d1d5db; padding: 0.55rem 0.7rem; text-align: left; }}
  th {{ background: #f3f4f6; }}
  .badge {{ padding: 0.15rem 0.5rem; border-radius: 4px; font-size: 0.85rem; font-weight: 600; }}
  .badge.ok {{ background: #dcfce7; color: #166534; }}
  .badge.gap {{ background: #fee2e2; color: #991b1b; }}
  .gaps {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1rem; }}
  .gap-box {{ border: 1px solid #e5e7eb; border-radius: 6px; padding: 0.8rem 1rem; background: #fafafa; }}
  .gap-box h3 {{ margin: 0 0 0.4rem; font-size: 0.95rem; }}
  .gap-box p {{ margin: 0; font-family: monospace; }}
</style>
</head>
<body>
  <h1>Traceability Matrix</h1>
  <div class="controls">
    <button onclick="filterRows('all')">All Rows</button>
    <button onclick="filterRows('gap')">Gaps Only</button>
  </div>
  <table>
    <thead>
      <tr>
        <th>Hazard</th>
        <th>Safety Function</th>
        <th>Requirement</th>
        <th>Design Element</th>
        <th>Tests</th>
        <th>Result</th>
      </tr>
    </thead>
    <tbody>
      {"".join(rows_html)}
    </tbody>
  </table>
  <h2>Gap Analysis</h2>
  <div class="gaps">{gap_cards}</div>
  <script>
    function filterRows(mode) {{
      document.querySelectorAll("tbody tr").forEach((tr) => {{
        tr.style.display = mode === "all" || tr.dataset.gap === "yes" ? "" : "none";
      }});
    }}
  </script>
</body>
</html>
"""
    out_path.write_text(doc, encoding="utf-8")



def main() -> int:
    root = Path(__file__).resolve().parent.parent
    doc_dir = root / "Doc" if (root / "Doc").exists() else root / "docs"
    test_dir = root / "Tests" if (root / "Tests").exists() else root / "tests"
    out_path = root / "Reports" / "traceability.md"

    reqs, designs = parse_markdown_tables(doc_dir)
    tests = parse_tests(test_dir)

    covered_reqs = {rid for tc in tests for rid in tc.reqs}
    reqs_no_test = sorted(rid for rid in reqs if rid not in covered_reqs)

    bva_dds = {did for tc in tests if tc.has_bva for did in tc.dds}
    designs_no_bva = sorted(
        did for did, d in designs.items() if d.input_range and did not in bva_dds
    )

    tests_no_req = [tc.test_id for tc in tests if not tc.reqs]
    html_path = root / "Reports" / "traceability_report" / "traceability.html"
    write_traceability_html(
        out_path=html_path,
        reqs=reqs,
        designs=designs,
        tests=tests,
        reqs_no_test=reqs_no_test,
        designs_no_bva=designs_no_bva,
        tests_no_req=tests_no_req,
    )

    has_gaps = bool(reqs_no_test or designs_no_bva or tests_no_req)
    if has_gaps:
        print("TRACEABILITY GAPS DETECTED:", file=sys.stderr)
        if reqs_no_test:
            print(f"  Requirements with no test: {', '.join(reqs_no_test)}", file=sys.stderr)
        if designs_no_bva:
            print(f"  Design elements with input range but no BVA test: {', '.join(designs_no_bva)}", file=sys.stderr)
        if tests_no_req:
            print(f"  Tests with no requirement: {', '.join(tests_no_req)}", file=sys.stderr)
        return 1

    print(f"Traceability complete with 0 gaps. Report written to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
