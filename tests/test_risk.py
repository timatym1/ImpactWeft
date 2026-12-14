import unittest

from impactweft.risk import assess_impact, is_test_file


class ImpactRiskTests(unittest.TestCase):
    def test_separates_tests_from_production_and_suggests_pytest(self):
        impact = {
            "changed_files": ["src/core.py"],
            "impact_evidence": [
                {"file": "src/api.py"}, {"file": "tests/test_api.py"},
                {"file": "src/service.py"},
            ],
        }
        result = assess_impact(impact)
        self.assertEqual(result["level"], "LOW")
        self.assertEqual(result["production_count"], 2)
        self.assertEqual(result["test_count"], 1)
        self.assertEqual(result["suggested_test_command"], "pytest tests/test_api.py")

    def test_high_risk_is_based_on_production_count(self):
        impact = {"changed_files": [], "impact_evidence": [
            {"file": "src/module_%s.py" % index} for index in range(8)
        ]}
        self.assertEqual(assess_impact(impact)["level"], "HIGH")

    def test_recognizes_common_test_names(self):
        self.assertTrue(is_test_file("packages/ui/__tests__/button.tsx"))
        self.assertTrue(is_test_file("tests/test_store.py"))
        self.assertFalse(is_test_file("src/testimonial.py"))


if __name__ == "__main__":
    unittest.main()
