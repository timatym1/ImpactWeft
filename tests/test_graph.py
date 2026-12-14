import json
import tempfile
import unittest
from pathlib import Path

from impactweft.graph import write_dot


class GraphTests(unittest.TestCase):
    def test_dot_export_contains_only_resolved_edges_and_escapes_labels(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "graph.dot"
            files = [{"path": 'src/a"b.py'}, {"path": "src/c.py"}]
            edges = [
                {"source": 'src/a"b.py', "target": "src/c.py", "reference": "pkg\nname", "line": 12, "resolved": True},
                {"source": "src/c.py", "target": None, "reference": "external", "resolved": False},
            ]
            write_dot(files, edges, target)
            output = target.read_text(encoding="utf-8")
            self.assertIn("digraph dependencies", output)
            self.assertIn(json.dumps('src/a"b.py'), output)
            self.assertIn("label=" + json.dumps("pkg\nname @ 12"), output)
            self.assertNotIn("external", output)


if __name__ == "__main__":
    unittest.main()
