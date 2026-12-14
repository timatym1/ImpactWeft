import json
import os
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
            (project / "main.py").write_text("import json\n", encoding="utf-8")
            output = base / "reports"
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", str(project), "--output", str(output)],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads((output / "impactweft-report.json").read_text())
            self.assertEqual(data["summary"]["files_scanned"], 1)
            self.assertIsNone(data["change_impact"])
            self.assertTrue((output / "impactweft-report.md").is_file())

    def test_cli_reports_direct_and_transitive_impact(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            project = base / "sample"
            src = project / "src"
            src.mkdir(parents=True)
            (src / "store.ts").write_text("export const value = 1;\n", encoding="utf-8")
            (src / "service.ts").write_text("import { value } from './store';\n", encoding="utf-8")
            (src / "api.ts").write_text("import { value } from './service';\n", encoding="utf-8")
            output = base / "reports"
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", str(project),
                 "--output", str(output), "--changed", "./src/store.ts"],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads((output / "impactweft-report.json").read_text())
            self.assertEqual(data["change_impact"]["direct_dependents"], ["src/service.ts"])
            self.assertEqual(data["change_impact"]["transitive_dependents"], ["src/api.ts"])
            self.assertIn("src/service.ts", (output / "impactweft-report.md").read_text())

    def test_cli_reads_git_diff_and_exports_dot(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            project = base / "sample"
            project.mkdir()
            subprocess.run(["git", "-C", str(project), "init"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(project), "config", "user.email", "test@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(project), "config", "user.name", "Test"], check=True)
            (project / "main.py").write_text("import app.core\n", encoding="utf-8")
            (project / "app").mkdir()
            (project / "app" / "__init__.py").write_text("", encoding="utf-8")
            (project / "app" / "core.py").write_text("value = 1\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(project), "add", "."], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(project), "commit", "-m", "initial"], check=True, capture_output=True)
            (project / "app" / "core.py").write_text("value = 2\n", encoding="utf-8")
            output = base / "reports"
            dot = base / "graph.dot"
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", str(project), "--git-diff",
                 "--output", str(output), "--graph-dot", str(dot)],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads((output / "impactweft-report.json").read_text())
            self.assertEqual(data["change_impact"]["changed_files"], ["app/core.py"])
            self.assertTrue(dot.is_file())
            self.assertIn("app/core.py", dot.read_text(encoding="utf-8"))

    def test_cli_resolves_typescript_alias_barrel_transitive_impact(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            project = base / "sample"
            (project / "src/components").mkdir(parents=True)
            (project / "src/pages").mkdir(parents=True)
            (project / "tsconfig.json").write_text(
                '{"compilerOptions":{"baseUrl":".","paths":{"@/*":["src/*"]}}}',
                encoding="utf-8",
            )
            (project / "src/components/button.tsx").write_text(
                "export const Button = 1;\n", encoding="utf-8"
            )
            (project / "src/components/index.ts").write_text(
                "export { Button } from './button';\n", encoding="utf-8"
            )
            (project / "src/pages/home.tsx").write_text(
                "import { Button } from '@/components';\n", encoding="utf-8"
            )
            env = dict(os.environ)
            env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1])
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", str(project),
                 "--changed", "src/components/button.tsx"],
                capture_output=True, text=True, cwd=base, env=env
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Affected files: 2", result.stdout)
            self.assertIn("src/components/index.ts", result.stdout)
            self.assertIn(
                "src/components/index.ts:1 -> src/pages/home.tsx:1",
                result.stdout,
            )

    def test_cli_prints_impact_to_stdout_without_creating_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            project = base / "sample"
            project.mkdir()
            (project / "store.py").write_text("value = 1\n", encoding="utf-8")
            (project / "service.py").write_text("from store import value\n", encoding="utf-8")
            env = dict(os.environ)
            env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1])
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", str(project),
                 "--changed", "store.py"],
                capture_output=True, text=True, cwd=base, env=env
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Change impact", result.stdout)
            self.assertIn("service.py", result.stdout)
            self.assertFalse((base / "impactweft-output").exists())


    def test_cli_accepts_positional_changed_filename(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "store.py").write_text("value = 1\\n", encoding="utf-8")
            (project / "service.py").write_text("from store import value\\n", encoding="utf-8")
            env = dict(os.environ)
            env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1])
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", "store.py"],
                capture_output=True, text=True, cwd=project, env=env
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Changed: store.py", result.stdout)
            self.assertIn("service.py", result.stdout)

    def test_cli_defaults_to_git_diff_from_nested_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            nested = project / "src"
            nested.mkdir()
            subprocess.run(["git", "-C", str(project), "init"], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(project), "config", "user.email", "test@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(project), "config", "user.name", "Test"], check=True)
            (nested / "store.py").write_text("value = 1\\n", encoding="utf-8")
            (nested / "service.py").write_text("from store import value\\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(project), "add", "."], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(project), "commit", "-m", "initial"], check=True, capture_output=True)
            (nested / "store.py").write_text("value = 2\\n", encoding="utf-8")
            env = dict(os.environ)
            env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1])
            result = subprocess.run(
                [sys.executable, "-m", "impactweft"],
                capture_output=True, text=True, cwd=nested, env=env
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Changed: src/store.py", result.stdout)
            self.assertIn("src/service.py", result.stdout)

    def test_cli_writes_standalone_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "store.py").write_text("value = 1\\n", encoding="utf-8")
            (project / "service.py").write_text("from store import value\\n", encoding="utf-8")
            destination = project / "impact.html"
            env = dict(os.environ)
            env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1])
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", "store.py", "--html", str(destination)],
                capture_output=True, text=True, cwd=project, env=env
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(destination.is_file())
            self.assertIn("<svg", destination.read_text(encoding="utf-8"))

    def test_cli_reports_version(self):
        result = subprocess.run(
            [sys.executable, "-m", "impactweft", "--version"],
            capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0.6.0", result.stdout)

    def test_cli_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "sample"
            project.mkdir()
            (project / "main.py").write_text("pass\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", str(project), "--changed", "../outside.py"],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("changed path must stay inside repository", result.stderr)

    def test_cli_rejects_unknown_changed_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "sample"
            project.mkdir()
            (project / "main.py").write_text("pass\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", str(project), "--changed", "missing.py"],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("changed path(s) not found", result.stderr)

    def test_base_requires_git_diff(self):
        result = subprocess.run(
            [sys.executable, "-m", "impactweft", ".", "--base", "main"],
            capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("--base requires --git-diff", result.stderr)

    def test_missing_path_returns_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [sys.executable, "-m", "impactweft", str(Path(tmp) / "missing")],
                capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("ImpactWeft error:", result.stderr)


if __name__ == "__main__":
    unittest.main()
