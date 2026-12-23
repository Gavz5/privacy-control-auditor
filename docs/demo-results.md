# Reproducible demonstration results

These results were computed locally from the repository's fictional demo inputs. They demonstrate the workflow, not real operational performance.

## summary.json

```json
{
  "processes": 3,
  "controls": 24,
  "documented": 17,
  "missing": 5,
  "unknown": 2,
  "weighted_documentation_coverage_pct": 69.44,
  "gap_points": 22,
  "total_points": 72
}
```

## control_matrix.csv

```csv
process_id,control_key,control,weight,status,evidence,gap_points
PAYMENT_EVENT,purpose,Declared processing purpose,3,documented,DEMO-PUR-001,0
PAYMENT_EVENT,owner,Accountable process owner,2,documented,DEMO-ROLE-OPS,0
PAYMENT_EVENT,minimization,Data minimization rationale,3,documented,DEMO-MIN-001,0
PAYMENT_EVENT,retention,Retention and deletion schedule,3,missing,,3
PAYMENT_EVENT,access_review,Access review evidence,3,documented,DEMO-ACL-033,0
PAYMENT_EVENT,security,Security safeguards evidence,4,documented,DEMO-SEC-008,0
PAYMENT_EVENT,rights,Rights-handling workflow evidence,3,missing,,3
PAYMENT_EVENT,transfer,Transfer assessment or not-applicable rationale,3,documented,DEMO-TRANSFER-NOT-APPLICABLE,0
CUSTOMER_SUPPORT,purpose,Declared processing purpose,3,documented,DEMO-PUR-002,0
CUSTOMER_SUPPORT,owner,Accountable process owner,2,documented,DEMO-ROLE-CX,0
CUSTOMER_SUPPORT,minimization,Data minimization rationale,3,missing,,3
CUSTOMER_SUPPORT,retention,Retention and deletion schedule,3,documented,DEMO-RET-007,0
CUSTOMER_SUPPORT,access_review,Access review evidence,3,unknown,,3
CUSTOMER_SUPPORT,security,Security safeguards evidence,4,missing,,4
CUSTOMER_SUPPORT,rights,Rights-handling workflow evidence,3,documented,DEMO-RIGHTS-008,0
CUSTOMER_SUPPORT,transfer,Transfer assessment or not-applicable rationale,3,unknown,,3
ANALYTICS,purpose,Declared processing purpose,3,documented,DEMO-PUR-003,0
ANALYTICS,owner,Accountable process owner,2,documented,DEMO-ROLE-DA,0
ANALYTICS,minimization,Data minimization rationale,3,documented,DEMO-MIN-003,0
ANALYTICS,retention,Retention and deletion schedule,3,documented,DEMO-RET-003,0
ANALYTICS,access_review,Access review evidence,3,documented,DEMO-ACL-017,0
ANALYTICS,security,Security safeguards evidence,4,documented,DEMO-SEC-009,0
ANALYTICS,rights,Rights-handling workflow evidence,3,documented,DEMO-RIGHTS-009,0
ANALYTICS,transfer,Transfer assessment or not-applicable rationale,3,missing,,3
```

## remediation.csv

```csv
process_id,control_key,control,weight,status,evidence,gap_points
CUSTOMER_SUPPORT,security,Security safeguards evidence,4,missing,,4
ANALYTICS,transfer,Transfer assessment or not-applicable rationale,3,missing,,3
CUSTOMER_SUPPORT,access_review,Access review evidence,3,unknown,,3
CUSTOMER_SUPPORT,minimization,Data minimization rationale,3,missing,,3
CUSTOMER_SUPPORT,transfer,Transfer assessment or not-applicable rationale,3,unknown,,3
PAYMENT_EVENT,retention,Retention and deletion schedule,3,missing,,3
PAYMENT_EVENT,rights,Rights-handling workflow evidence,3,missing,,3
```
