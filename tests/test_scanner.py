import tempfile
import unittest
from pathlib import Path
from impactweft.scanner import detect_stack, scan_repository

class ScannerTests(unittest.TestCase):
    def test_scans_and_ignores_generated_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/"main.py").write_text("print('ok')")
            (root/"node_modules").mkdir()
            (root/"node_modules/hidden.js").write_text("")
            found=scan_repository(root)
            self.assertEqual([x["path"] for x in found],["main.py"])
            self.assertEqual(found[0]["language"],"Python")
    def test_detects_stack(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/"package.json").write_text("{}")
            (root/"tsconfig.json").write_text("{}")
            self.assertEqual(detect_stack(root,scan_repository(root)),["Node.js","TypeScript"])
    def test_rejects_invalid_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError): scan_repository(Path(tmp),0)

    def test_skips_symlink_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            outside=root.parent/"impactweft-outside-test.txt"
            outside.write_text("outside")
            try:
                (root/"linked.txt").symlink_to(outside)
                self.assertEqual(scan_repository(root),[])
            finally:
                outside.unlink(missing_ok=True)

if __name__=="__main__": unittest.main()
