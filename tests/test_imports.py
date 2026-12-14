import tempfile
import unittest
from pathlib import Path
from repomind.imports import build_dependency_edges, extract_imports

class ImportTests(unittest.TestCase):
    def test_python_imports_are_parsed_without_execution(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"module.py"; p.write_text("import json\nfrom pathlib import Path\n")
            self.assertEqual(extract_imports(p,"module.py"),["json","pathlib"])
    def test_resolves_relative_ts_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/"src").mkdir()
            (root/"src/main.ts").write_text("import { x } from './util';")
            (root/"src/util.ts").write_text("export const x = 1;")
            edges=build_dependency_edges(root,[{"path":"src/main.ts"},{"path":"src/util.ts"}])
            self.assertEqual(edges[0]["target"],"src/util.ts")
            self.assertTrue(edges[0]["resolved"])
    def test_invalid_python_syntax_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"broken.py"; p.write_text("def broken(:")
            self.assertEqual(extract_imports(p,"broken.py"),[])

if __name__=="__main__": unittest.main()
