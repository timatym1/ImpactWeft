import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CliUxTests(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
