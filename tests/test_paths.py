import tempfile
import unittest
from pathlib import Path

from impactweft.paths import find_repository_root, resolve_changed_paths


class PathResolutionTests(unittest.TestCase):
    def test_detects_git_root_from_nested_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".git").mkdir()
            nested = root / "src" / "pkg"
            nested.mkdir(parents=True)
            self.assertEqual(find_repository_root(nested), root)

    def test_resolves_unique_basename_and_windows_separators(self):
        files = [{"path": "src/pkg/store.py"}, {"path": "src/pkg/api.py"}]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(resolve_changed_paths(["store.py", "src" + chr(92) + "pkg" + chr(92) + "api.py"], root, files),
                             ["src/pkg/api.py", "src/pkg/store.py"])

    def test_rejects_ambiguous_basename_with_candidates(self):
        files = [{"path": "src/a/ctx.py"}, {"path": "src/b/ctx.py"}]
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "ambiguous file"):
                resolve_changed_paths(["ctx.py"], Path(tmp), files)

    def test_suggests_similar_path(self):
        files = [{"path": "impactweft/cli.py"}]
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "Did you mean"):
                resolve_changed_paths(["impactweft/clii.py"], Path(tmp), files)

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "stay inside"):
                resolve_changed_paths(["../outside.py"], Path(tmp), [{"path": "main.py"}])


if __name__ == "__main__":
    unittest.main()
