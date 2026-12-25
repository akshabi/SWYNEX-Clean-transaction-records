"""Runs the three validation cases and writes observed results. Run from the repo root."""
import csv
import subprocess
import sys
from pathlib import Path

H = "order_id,date,region,category,quantity,unit_price,unit_cost,returned\n"
Path("tests/inputs/synthetic-empty.csv").write_text(H)
Path("tests/inputs/synthetic-violation.csv").write_text(
    H + "TEST-1,2026-02-30,North,Office,2,100,50,0\n"
    + "TEST-2,2026-02-10,North,Office,-1,100,50,0\n")

CASES = [
    ("T01", "Normal input", "data/retail-sales-raw.csv", "output",
     "Exit 0 and row counts reconcile", 0, "reconciled=True"),
    ("T02", "Missing or empty input", "tests/inputs/synthetic-empty.csv",
     "tests/evidence/T02", "Non-zero exit with an error message", 1, "input is empty"),
    ("T03", "Constraint violation (synthetic bad date and negative quantity)",
     "tests/inputs/synthetic-violation.csv", "tests/evidence/T03",
     "Both rows quarantined, none accepted", 0, "quarantined=2"),
]
results = []
for test_id, name, source, out, expected, code, text in CASES:
    run = subprocess.run([sys.executable, "src/clean.py", source, out],
                         capture_output=True, text=True)
    seen = run.stdout + run.stderr
    evidence = f"tests/evidence/{test_id}.log"
    Path(evidence).write_text(f"input={source}\nexit_code={run.returncode}\n{seen}")
    ok = run.returncode == code and text in seen
    if test_id == "T03":
        ok = ok and "accepted=0" in seen
    observed = f"exit {run.returncode}; " + " | ".join(x.strip() for x in seen.splitlines())
    results.append([test_id, name, expected, observed, "PASS" if ok else "FAIL", evidence])
with open("tests/validation-results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    w.writerows(results)
for r in results:
    print(r[0], r[4])
