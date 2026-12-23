import unittest
import json
from pathlib import Path
import public_study

class PublicStudyTests(unittest.TestCase):
    def test_case_invariants(self):
        r=public_study.run()
        self.assertEqual(r["mapped_local_controls"],8)
        self.assertEqual(r["implementation_controls_assessed"],0)
        self.assertTrue(all(x["implementation_evidence"]=="not assessed" for x in r["mapping"]))
        self.assertEqual(len(set(x["local_control"] for x in r["mapping"])),8)
    def test_published_output_reproducible(self):
        expected=json.loads(Path(__file__).with_name("public_results.json").read_text())
        self.assertEqual(public_study.run(),expected)

if __name__ == "__main__":
    unittest.main()
