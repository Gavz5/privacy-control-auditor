import unittest
from audit import audit,CONTROLS
from public_study import run

class ReviewTests(unittest.TestCase):
    def test_placeholder_is_not_documentation(self):
        for token in ("N/A","pending","TBD","not applicable"):
            _,_,s=audit([dict(process_id="A",evidence={"security":token})])
            self.assertEqual(s["documented"],0)
            self.assertEqual(s["security_gap_count"],1)
    def test_duplicate_and_typo(self):
        with self.assertRaises(ValueError):
            audit([dict(process_id=i,evidence={}) for i in ("A"," A ")])
        with self.assertRaises(ValueError):
            audit([dict(process_id="A",evidence={"secuirty":"REF-1"})])
    def test_documentation_not_implementation(self):
        _,_,s=audit([dict(process_id="A",evidence={k:"REF-"+k for k,_,_ in CONTROLS})])
        self.assertEqual(s["weighted_documentation_coverage_pct"],100)
        self.assertFalse(s["evidence_independently_verified"])
        self.assertFalse(s["compliance_determined"])
    def test_weights_and_security_gap(self):
        _,_,s=audit([dict(process_id="A",evidence={"security":"REF-SEC"})])
        self.assertGreater(s["weighted_documentation_coverage_pct"],s["unweighted_documentation_coverage_pct"])
        self.assertEqual(s["security_gap_count"],0)
    def test_reference_never_claims_actual_audit(self):
        r=run()
        self.assertEqual(r["implementation_controls_assessed"],0)
        self.assertTrue(all(x["implementation_evidence"]=="not assessed" for x in r["mapping"]))
