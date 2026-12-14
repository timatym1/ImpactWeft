import unittest

from impactweft.html_report import render_html


class HtmlReportTests(unittest.TestCase):
    def test_renders_standalone_svg_report_and_escapes_title(self):
        report = {
            "repository": "sample <repo>",
            "change_impact": {
                "changed_files": ["src/store.py"],
                "impact_evidence": [{
                    "file": "src/api.py", "depth": 1,
                    "chain": [{"target": "src/store.py", "source": "src/api.py"}],
                }],
            },
        }
        output = render_html(report)
        self.assertIn("<svg", output)
        self.assertIn("src/store.py", output)
        self.assertIn("sample &lt;repo&gt;", output)
        self.assertNotIn("https://", output)
        self.assertIn("String.fromCharCode(10)", output)


if __name__ == "__main__":
    unittest.main()
