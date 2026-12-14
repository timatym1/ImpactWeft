import subprocess
import tempfile
import unittest
from pathlib import Path

from impactweft.git_changes import collect_changed_paths


class GitChangeTests(unittest.TestCase):
    def run_git(self, root, *args):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)

    def test_collects_modified_and_untracked_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.run_git(root, "init")
            self.run_git(root, "config", "user.email", "test@example.invalid")
            self.run_git(root, "config", "user.name", "Test")
            (root / "tracked.py").write_text("value = 1\n", encoding="utf-8")
            self.run_git(root, "add", "tracked.py")
            self.run_git(root, "commit", "-m", "initial")
            (root / "tracked.py").write_text("value = 2\n", encoding="utf-8")
            (root / "new file.py").write_text("value = 3\n", encoding="utf-8")
            self.assertEqual(collect_changed_paths(root), ["new file.py", "tracked.py"])

    def test_includes_deleted_tracked_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.run_git(root, "init")
            self.run_git(root, "config", "user.email", "test@example.invalid")
            self.run_git(root, "config", "user.name", "Test")
            (root / "gone.py").write_text("value = 1\n", encoding="utf-8")
            self.run_git(root, "add", "gone.py")
            self.run_git(root, "commit", "-m", "initial")
            (root / "gone.py").unlink()
            self.assertEqual(collect_changed_paths(root), ["gone.py"])

    def test_collects_staged_files_before_first_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.run_git(root, "init")
            (root / "staged.py").write_text("value = 1\n", encoding="utf-8")
            self.run_git(root, "add", "staged.py")
            self.assertEqual(collect_changed_paths(root), ["staged.py"])

    def test_non_git_directory_returns_clear_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                collect_changed_paths(Path(tmp))


if __name__ == "__main__":
    unittest.main()
