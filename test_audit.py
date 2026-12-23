import unittest
from audit import audit, CONTROLS

class AuditTests(unittest.TestCase):
    def test_missing_and_unknown_not_documented(self):
        rows, queue, summary=audit([{"process_id":"A","evidence":{"purpose":"E-1","owner":None}}])
        self.assertEqual(len(rows),len(CONTROLS))
        self.assertEqual(summary["documented"],1)
        self.assertEqual(summary["missing"],1)
        self.assertEqual(summary["unknown"],6)
        self.assertEqual(queue[0]["control_key"], "security")
    def test_full_documentation(self):
        _, q, s=audit([{"process_id":"A","evidence":{x[0]:"DEMO" for x in CONTROLS}}])
        self.assertEqual(s["weighted_documentation_coverage_pct"],100.0)
        self.assertFalse(q)
    def test_duplicate_invalid(self):
        with self.assertRaises(ValueError):
            audit([{"process_id":"A","evidence":{}}]*2)

if __name__=="__main__":
    unittest.main()
