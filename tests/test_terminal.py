import unittest

from impactweft.terminal import render_summary


class TerminalSummaryTests(unittest.TestCase):
    def test_renders_changed_files_and_import_evidence(self):
        report = {
            "repository": "sample",
            "summary": {
                "files_scanned": 3,
                "languages": {"Python": 3},
            },
            "detected_stack": ["Python"],
            "change_impact": {
                "changed_files": ["src/store.py"],
                "affected_files": 2,
                "impact_evidence": [
                    {
                        "file": "src/api.py",
                        "depth": 2,
                        "chain": [
                            {"source": "src/service.py", "line": 4},
                            {"source": "src/api.py", "line": 8},
                        ],
                    },
                    {
                        "file": "src/service.py",
                        "depth": 1,
                        "chain": [{"source": "src/service.py", "line": 4}],
                    },
                ],
            },
        }

        output = render_summary(report)

        self.assertIn("ImpactWeft · sample", output)
        self.assertIn("Changed: src/store.py", output)
        self.assertIn("src/service.py:4", output)
        self.assertIn("src/api.py:8", output)
        self.assertLess(output.index("src/service.py"), output.index("src/api.py"))

    def test_explains_when_no_change_set_was_provided(self):
        report = {
            "repository": "sample",
            "summary": {"files_scanned": 1, "languages": {"Python": 1}},
            "detected_stack": [],
            "change_impact": None,
        }

        output = render_summary(report)

        self.assertIn("No change set supplied", output)
        self.assertIn("--git-diff", output)


if __name__ == "__main__":
    unittest.main()
