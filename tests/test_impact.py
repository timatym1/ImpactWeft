import unittest

from impactweft.impact import analyze_change_impact


class ChangeImpactTests(unittest.TestCase):
    def setUp(self):
        self.edges = [
            {"source": "src/api.py", "target": "src/service.py", "reference": "src.service", "line": 4, "resolved": True},
            {"source": "src/service.py", "target": "src/store.py", "reference": "src.store", "line": 8, "resolved": True},
            {"source": "src/web.py", "target": "src/api.py", "reference": "src.api", "line": 2, "resolved": True},
            {"source": "src/store.py", "target": "src/api.py", "reference": "src.api", "line": 1, "resolved": True},
            {"source": "src/other.py", "target": None, "reference": "external", "line": 1, "resolved": False},
        ]

    def test_finds_transitive_dependents_and_handles_cycles(self):
        result = analyze_change_impact(["src/store.py"], self.edges)
        self.assertEqual(result["direct_dependents"], ["src/service.py"])
        self.assertEqual(result["transitive_dependents"], ["src/api.py", "src/web.py"])
        self.assertEqual(result["affected_files"], 3)
        self.assertEqual(result["confidence"], "static-import-evidence")
        proof = next(item for item in result["impact_evidence"] if item["file"] == "src/web.py")
        self.assertEqual([edge["source"] for edge in proof["chain"]], ["src/service.py", "src/api.py", "src/web.py"])

    def test_deduplicates_changed_paths_and_preserves_unique_inputs(self):
        result = analyze_change_impact(
            ["src/store.py", "src/store.py", "missing.py"], self.edges
        )
        self.assertEqual(result["changed_files"], ["missing.py", "src/store.py"])
        self.assertEqual(result["direct_dependents"], ["src/service.py"])

    def test_empty_changes_return_empty_impact(self):
        result = analyze_change_impact([], self.edges)
        self.assertEqual(result["affected_files"], 0)
        self.assertEqual(result["direct_dependents"], [])


if __name__ == "__main__":
    unittest.main()
