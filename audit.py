"""Evidence gap assessment for fictional process inventories."""
import argparse
import csv
import json
from pathlib import Path

CONTROLS = (
    ("purpose", "Declared processing purpose", 3),
    ("owner", "Accountable process owner", 2),
    ("minimization", "Data minimization rationale", 3),
    ("retention", "Retention and deletion schedule", 3),
    ("access_review", "Access review evidence", 3),
    ("security", "Security safeguards evidence", 4),
    ("rights", "Rights-handling workflow evidence", 3),
    ("transfer", "Transfer assessment or not-applicable rationale", 3),
)


def audit(processes):
    if not isinstance(processes, list) or not processes:
        raise ValueError("inventory must be a non-empty array")
    rows = []
    seen = set()
    for process in processes:
        if not isinstance(process, dict):
            raise ValueError("process must be an object")
        identifier = process.get("process_id")
        identifier=identifier.strip() if isinstance(identifier,str) else ""
        if not identifier or identifier in seen:
            raise ValueError("process_id must be unique and non-empty")
        seen.add(identifier)
        evidence = process.get("evidence")
        if not isinstance(evidence, dict):
            raise ValueError("evidence must be an object")
        if set(evidence)-{key for key,_,_ in CONTROLS}:
            raise ValueError("Unknown evidence control key")
        for key, control, weight in CONTROLS:
            ref = evidence.get(key)
            placeholder={"n/a","na","none","pending","unknown","-","tbd","not applicable","null"}
            valid_ref=isinstance(ref,str) and bool(ref.strip()) and ref.strip().casefold() not in placeholder
            status = ("unknown" if key not in evidence else
                      "documented" if valid_ref else "missing")
            rows.append(dict(process_id=identifier, control_key=key, control=control,
                             weight=weight, status=status,
                             evidence=ref.strip() if status=="documented" else "",
                             gap_points=0 if status=="documented" else weight))
    backlog = sorted((r for r in rows if r["gap_points"]),
                     key=lambda r: (-r["gap_points"], r["process_id"], r["control_key"]))
    total = sum(r["weight"] for r in rows)
    gap = sum(r["gap_points"] for r in rows)
    summary = dict(processes=len(processes), controls=len(rows),
                   documented=sum(r["status"]=="documented" for r in rows),
                   missing=sum(r["status"]=="missing" for r in rows),
                   unknown=sum(r["status"]=="unknown" for r in rows),
                   weighted_documentation_coverage_pct=round(100*(total-gap)/total, 2),
                   gap_points=gap, total_points=total,
                   unweighted_documentation_coverage_pct=round(100*sum(r["status"]=="documented" for r in rows)/len(rows),2),
                   security_gap_count=sum(r["control_key"]=="security" and r["status"]!="documented" for r in rows),
                   evidence_independently_verified=False, compliance_determined=False)
    return rows, backlog, summary


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--demo",action="store_true")
    p.add_argument("--input")
    p.add_argument("--out",default="output")
    a=p.parse_args()
    path=Path(__file__).with_name("demo_inventory.json") if a.demo else a.input
    if not path:
        p.error("Choose --demo or --input")
    inventory=json.loads(Path(path).read_text(encoding="utf-8"))
    rows, backlog, summary=audit(inventory)
    out=Path(a.out)
    out.mkdir(parents=True,exist_ok=True)
    for filename, records in (("control_matrix.csv",rows),("remediation.csv",backlog)):
        with (out/filename).open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(records)
    (out/"summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))


if __name__=="__main__":
    main()
