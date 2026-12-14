import tempfile
import unittest
from pathlib import Path

from impactweft.imports import build_dependency_edges, extract_imports


class ImportTests(unittest.TestCase):
    def test_extracts_python_imports_without_execution(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "module.py"
            path.write_text("import json\nfrom pathlib import Path\n", encoding="utf-8")
            self.assertEqual(extract_imports(path, "module.py"), ["json", "pathlib"])

    def test_resolves_relative_typescript_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src").mkdir()
            (root / "src" / "main.ts").write_text("import { x } from './util';", encoding="utf-8")
            (root / "src" / "util.ts").write_text("export const x = 1;", encoding="utf-8")
            scanned = [{"path": "src/main.ts"}, {"path": "src/util.ts"}]
            edges = build_dependency_edges(root, scanned)
            self.assertEqual(edges[0]["target"], "src/util.ts")
            self.assertTrue(edges[0]["resolved"])


    def test_tree_sitter_resolves_aliases_and_barrel_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            files = {
                "tsconfig.json": '{"compilerOptions":{"baseUrl":".","paths":{"@/*":["src/*"]}}}',
                "src/main.ts": 'import { Button } from "@/components";',
                "src/components/index.ts": 'export { Button } from "./Button";',
                "src/components/Button.tsx": "export const Button = () => null;",
            }
            for name, source in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(source, encoding="utf-8")
            scanned = [{"path": name} for name in files if name.endswith((".ts", ".tsx"))]
            edges = build_dependency_edges(root, scanned)
            by_source = {edge["source"]: edge for edge in edges}
            self.assertEqual(by_source["src/main.ts"]["target"], "src/components/index.ts")
            self.assertEqual(by_source["src/main.ts"]["resolver"], "tsconfig-paths")
            self.assertEqual(by_source["src/components/index.ts"]["target"], "src/components/Button.tsx")
            self.assertEqual(by_source["src/components/index.ts"]["resolver"], "js-ts-tree-sitter")

    def test_tree_sitter_ignores_comments_and_extracts_require_and_dynamic_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "main.js"
            source.write_text(
                "// import './missing';\\n"
                'const text = "import \'./nope\'";\\n'
                "const a = require('./a');\\n"
                "const b = import('./b');\\n",
                encoding="utf-8"
            )
            self.assertEqual(extract_imports(source, "main.js"), ["./a", "./b"])

    def test_resolves_absolute_and_relative_python_imports(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            files = {
                "app/__init__.py": "",
                "app/main.py": "import app.services.user\nfrom . import helpers\n",
                "app/helpers.py": "",
                "app/services/__init__.py": "",
                "app/services/user.py": "",
            }
            for name, source in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(source, encoding="utf-8")
            edges = build_dependency_edges(root, [{"path": name} for name in files])
            targets = {edge["target"] for edge in edges if edge["source"] == "app/main.py" and edge["resolved"]}
            self.assertIn("app/services/user.py", targets)
            self.assertIn("app/helpers.py", targets)
            evidence = [edge for edge in edges if edge["source"] == "app/main.py"]
            self.assertEqual({edge["line"] for edge in evidence}, {1, 2})
            self.assertTrue(all(edge["resolver"] == "python-ast" for edge in evidence))

    def test_resolves_from_package_submodule_and_relative_parent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            files = {
                "pkg/__init__.py": "",
                "pkg/sub/__init__.py": "",
                "pkg/sub/worker.py": "from .. import config\nfrom pkg import sub\n",
                "pkg/config.py": "",
            }
            for name, source in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(source, encoding="utf-8")
            edges = build_dependency_edges(root, [{"path": name} for name in files])
            targets = {edge["target"] for edge in edges if edge["source"] == "pkg/sub/worker.py" and edge["resolved"]}
            self.assertIn("pkg/config.py", targets)
            self.assertIn("pkg/sub/__init__.py", targets)

    def test_relative_import_at_repository_root_is_not_resolved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "main.py").write_text("from . import helper\n", encoding="utf-8")
            (root / "helper.py").write_text("", encoding="utf-8")
            edges = build_dependency_edges(root, [{"path": "main.py"}, {"path": "helper.py"}])
            self.assertEqual(len(edges), 1)
            self.assertFalse(edges[0]["resolved"])

    def test_external_python_imports_remain_unresolved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "main.py").write_text("import requests\n", encoding="utf-8")
            edges = build_dependency_edges(root, [{"path": "main.py"}])
            self.assertEqual(len(edges), 1)
            self.assertFalse(edges[0]["resolved"])
            self.assertIsNone(edges[0]["target"])

    def test_invalid_python_syntax_returns_no_imports(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "broken.py"
            path.write_text("def broken(:", encoding="utf-8")
            self.assertEqual(extract_imports(path, "broken.py"), [])


if __name__ == "__main__":
    unittest.main()
