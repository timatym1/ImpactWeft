import tempfile
import unittest
from pathlib import Path

from impactweft.imports import build_dependency_edges
from impactweft.js_ts import extract_js_imports


class JavaScriptResolutionTests(unittest.TestCase):
    def test_ignores_comments_and_reads_static_dynamic_and_require_imports(self):
        source = """// import './ignored';
/* export { x } from './also-ignored'; */
import value from './value';
export { value } from './barrel';
const lazy = import('./lazy');
const required = require('./common');
"""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "main.ts").write_text(source, encoding="utf-8")
            names = ("value.ts", "barrel.ts", "lazy.ts", "common.ts")
            for name in names:
                (root / name).write_text("export {};", encoding="utf-8")
            files = [{"path": name} for name in ("main.ts", *names)]
            edges = build_dependency_edges(root, files)
            self.assertEqual(
                {edge["target"] for edge in edges if edge["resolved"]},
                {"value.ts", "barrel.ts", "lazy.ts", "common.ts"},
            )
            self.assertTrue(all(edge["resolver"] == "js-ts-lexer" for edge in edges))

    def test_resolves_tsconfig_alias_and_index_barrel(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src/components").mkdir(parents=True)
            (root / "src/pages").mkdir(parents=True)
            (root / "tsconfig.json").write_text(
                '{"compilerOptions":{"baseUrl":".","paths":{"@/*":["src/*"],"~/*":["src/*"]}}}',
                encoding="utf-8",
            )
            (root / "src/pages/home.tsx").write_text(
                "import { Button } from '@/components';\n", encoding="utf-8"
            )
            (root / "src/components/index.ts").write_text(
                "export { Button } from './button';\n", encoding="utf-8"
            )
            (root / "src/components/button.tsx").write_text(
                "export const Button = 1;\n", encoding="utf-8"
            )
            files = [{"path": name} for name in (
                "src/pages/home.tsx", "src/components/index.ts", "src/components/button.tsx"
            )]
            edges = build_dependency_edges(root, files)
            self.assertEqual(edges[0]["target"], "src/components/index.ts")
            self.assertEqual(edges[0]["line"], 1)

    def test_resolves_jsconfig_alias_and_mts_extension(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app").mkdir()
            (root / "jsconfig.json").write_text(
                '{"compilerOptions":{"baseUrl":".","paths":{"~/*":["app/*"]}}}',
                encoding="utf-8",
            )
            (root / "main.js").write_text("import x from '~/helper';", encoding="utf-8")
            (root / "app/helper.mts").write_text("export default 1;", encoding="utf-8")
            edges = build_dependency_edges(
                root, [{"path": "main.js"}, {"path": "app/helper.mts"}]
            )
            self.assertEqual(edges[0]["target"], "app/helper.mts")

    def test_ignores_property_methods_and_non_literal_dynamic_imports(self):
        source = """obj.require('./not-a-module');
obj.import('./also-not-a-module');
const computed = import(`./chunk-${name}`);
const literal = import('./literal');
"""
        self.assertEqual(extract_js_imports(source), [("./literal", 4)])


if __name__ == "__main__":
    unittest.main()
