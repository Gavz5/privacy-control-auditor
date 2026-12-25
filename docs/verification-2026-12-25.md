# Verification • 25 December 2026

Tested revision [10423a1](https://github.com/Gavz5/privacy-control-auditor/tree/10423a15bde87d33ad28625c6505699ea424df6c). Python 3.12.16, local run. All 10 tests passed. The rerun matched [the saved results](../public_results.json) by JSON value.

Eight illustrative mappings to NIST Privacy Framework 1.1 were checked. No organisation’s implementation was assessed.

## Worked example

Separate teaching example with hypothetical inputs. Copy into Python 3 with assertions enabled. [Reference](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/)

```python
# Data minimisation | illustrative band counts, no personal records
def bounds(bands, cutoff):
    assert all(lo <= hi and n >= 0 for lo,hi,n in bands)
    return (sum(n for lo,hi,n in bands if hi < cutoff),
            sum(n for lo,hi,n in bands if lo < cutoff))
bands = [(20,29,250),(30,39,400),(40,49,350)]
assert sum(n for _,_,n in bands) == 1000
assert bounds(bands,30) == (250,250)
assert bounds(bands,35) == (250,650)
print("Possible count below 35", bounds(bands,35))
```

Observed output

```text
Possible count below 35 (250, 650)
```

## Reproduce the project checks

From the tested revision run `python -m unittest discover -v` and `python public_study.py`. Compare the second command’s JSON with public_results.json. The test count excludes any separate teaching example above. These checks cover the documented scenarios only.

[Technical review](technical_review.md)

```text
test_duplicate_invalid (test_audit.AuditTests.test_duplicate_invalid) ... ok
test_full_documentation (test_audit.AuditTests.test_full_documentation) ... ok
test_missing_and_unknown_not_documented (test_audit.AuditTests.test_missing_and_unknown_not_documented) ... ok
test_documentation_not_implementation (test_deep_review.ReviewTests.test_documentation_not_implementation) ... ok
test_duplicate_and_typo (test_deep_review.ReviewTests.test_duplicate_and_typo) ... ok
test_placeholder_is_not_documentation (test_deep_review.ReviewTests.test_placeholder_is_not_documentation) ... ok
test_reference_never_claims_actual_audit (test_deep_review.ReviewTests.test_reference_never_claims_actual_audit) ... ok
test_weights_and_security_gap (test_deep_review.ReviewTests.test_weights_and_security_gap) ... ok
test_case_invariants (test_public_study.PublicStudyTests.test_case_invariants) ... ok
test_published_output_reproducible (test_public_study.PublicStudyTests.test_published_output_reproducible) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK
```
