# Privacy Control Auditor

A lightweight, evidence-driven privacy control assessment tool for an illustrative FinTech data inventory. It converts process-level inputs into a prioritized remediation queue and coverage metrics.

**All records are synthetic.** The control catalogue is a demonstrative engineering checklist inspired by principles of the DPDP Act and GDPR; it is not a legal determination, formal regulatory mapping or certification.

## What it does
- Checks declared purpose, accountable owner, data minimization rationale, retention, access review, security safeguards, rights-handling evidence and transfer review.
- Distinguishes missing information, missing evidence and documented controls.
- Applies transparent severity weights and clearly separates unknowns from verified outcomes.
- Exports a structured control matrix, risk-prioritized backlog and JSON summary (no personal records).

```mermaid
flowchart LR
 A[Process inventory] --> B[Control checks]
 B --> C[Evidence and status]
 C --> D[Severity weighted priorities]
 D --> E[Remediation CSV and coverage JSON]
```

## Run
Python 3.10+; standard library only.
```bash
python audit.py --demo --out output
python -m unittest discover -v
```
To assess a test inventory: `python audit.py --input inventory.json --out output`. Use an array of process objects; see `demo_inventory.json` for schema. Evidence values: non-empty reference strings (e.g. a synthetic evidence identifier) or null. An evidence reference is not independent validation.

## Design decisions
Critical controls have higher weights. The severity score measures documentation gaps, not legal risk probability. Missing evidence never counts as satisfied. No names, account details, real consent records or sensitive information are required.

## Portfolio relevance
Privacy operations, regulatory technology, data governance, GRC, internal audit and evidence management.

## Reproducible demonstration result
Demo result: 3 processes, 24 control checks, 17 documented, 5 missing and 2 unknown; weighted documentation coverage = 69.44%.

The three unit tests included in this repository passed locally.
