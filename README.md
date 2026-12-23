# Privacy Control Auditor

## Technical review (24 December 2026)

Added placeholder and typo rejection, separate security gaps and weighted/unweighted documentation coverage; references do not establish compliance. **10 local tests passed.** Read the [technical review](docs/technical_review.md) for verified results, failure cases, reproduction steps and limitations.

## Public-data / public-reference case study (23 December 2026)

A separate reference mapping links all eight local checklist items to relevant published NIST Privacy Framework 1.1 category/subcategory identifiers (8 December 2026), with independently authored review prompts. This is an illustrative partial mapping, not a formal legal crosswalk. No real organizational implementation evidence has been assessed; mapping coverage is not compliance. The synthetic process-inventory assessment remains useful for demonstrating missing evidence and prioritization.

Reproduce: `python public_study.py`; verify: `python -m unittest discover -v`. Inspect the [published result](public_results.json) and [runner](public_study.py). 
**Source:** [NIST Privacy Framework 1.1, December 8, 2026](https://www.nist.gov/system/files/documents/2026/12/08/NIST%20Privacy%20Framework%201.1%20Core.pdf); Core Tables 1–2. Category/subcategory identifiers and independently authored review prompts only; no claim of NIST endorsement.



A lightweight, evidence-driven privacy control assessment tool for an illustrative FinTech data inventory. It converts process-level inputs into a prioritized remediation queue and coverage metrics.

**The original process inventory is synthetic; the public-reference study maps controls to NIST's published framework.** The control catalogue is a demonstrative engineering checklist inspired by principles of the DPDP Act and GDPR; it is not a legal determination, formal regulatory mapping or certification.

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

See the updated test count above.
