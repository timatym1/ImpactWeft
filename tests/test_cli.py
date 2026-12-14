import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CliTests(unittest.TestCase):
    def test_cli_writes_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            project = base / "sample"
            project.mkdir()
            (project / "main.py").write_text("import json\n")
            output = base / "reports"
            result = subprocess.run(
                [sys.executable, "-m", "repomind", str(project), "--output", str(output)],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads((output / "repomind-report.json").read_text())
            self.assertEqual(data["summary"]["files_scanned"], 1)
            self.assertIsNone(data["change_impact"])
            self.assertTrue((output / "repomind-report.md").is_file())

    def test_cli_reports_direct_and_transitive_impact(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            project = base / "sample"
            src = project / "src"
            src.mkdir(parents=True)
            (src / "store.ts").write_text("export const value = 1;\n")
            (src / "service.ts").write_text("import { value } from './store';\n")
            (src / "api.ts").write_text("import { value } from './service';\n")
            output = base / "reports"
            result = subprocess.run(
                [sys.executable, "-m", "repomind", str(project),
                 "--output", str(output), "--changed", "src/store.ts"],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads((output / "repomind-report.json").read_text())
            self.assertEqual(data["change_impact"]["direct_dependents"], ["src/service.ts"])
            self.assertEqual(data["change_impact"]["transitive_dependents"], ["src/api.ts"])
            markdown = (output / "repomind-report.md").read_text()
            self.assertIn("## Change impact", markdown)

    def test_cli_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            project = base / "sample"
            project.mkdir()
            (project / "main.py").write_text("pass\n")
            result = subprocess.run(
                [sys.executable, "-m", "repomind", str(project), "--changed", "../outside.py"],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("changed path must stay inside repository", result.stderr)

    def test_cli_rejects_unknown_changed_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            project = base / "sample"
            project.mkdir()
            (project / "main.py").write_text("pass\\n")
            result = subprocess.run(
                [sys.executable, "-m", "repomind", str(project), "--changed", "missing.py"],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("changed path(s) not found", result.stderr)

    def test_missing_path_returns_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [sys.executable, "-m", "repomind", str(Path(tmp) / "missing")],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("RepoMind error:", result.stderr)


if __name__ == "__main__":
    unittest.main()
