import json
import tempfile
import unittest
from pathlib import Path

from impactweft.imports import build_dependency_edges
from impactweft.report import build_report, to_markdown
from impactweft.scanner import detect_stack, scan_repository


class RepositoryDiagnosticsTests(unittest.TestCase):
    def test_nested_worker_stack_and_jsonc_are_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            worker = root / "worker"
            worker.mkdir()
            (worker / "package.json").write_text(json.dumps({
                "dependencies": {"hono": "^4.0.0", "ai": "^5.0.0"}
            }), encoding="utf-8")
            (worker / "package-lock.json").write_text("{}", encoding="utf-8")
            (worker / "tsconfig.json").write_text('{"compilerOptions": {}}', encoding="utf-8")
            (worker / "wrangler.jsonc").write_text('{ "name": "worker" }', encoding="utf-8")
            (worker / "src.ts").write_text("export {};", encoding="utf-8")

            files = scan_repository(root)
            stack = detect_stack(root, files)

            self.assertIn("Node.js (worker)", stack)
            self.assertIn("npm (worker)", stack)
            self.assertIn("Hono (worker)", stack)
            self.assertIn("TypeScript (worker)", stack)
            self.assertIn("Cloudflare Workers (worker)", stack)
            jsonc = next(item for item in files if item["path"] == "worker/wrangler.jsonc")
            self.assertEqual(jsonc["language"], "JSON")

    def test_imports_distinguish_local_alias_external_builtin_and_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            worker = root / "worker"
            (worker / "src/agents/observability").mkdir(parents=True)
            (worker / "src/agents/models").mkdir(parents=True)
            (worker / "package.json").write_text(
                '{"dependencies":{"ai":"^5.0.0"}}', encoding="utf-8"
            )
            (worker / "tsconfig.json").write_text(
                '{"compilerOptions":{"paths":{"agents/*":["src/agents/*"]}}}',
                encoding="utf-8",
            )
            source = worker / "src/index.ts"
            source.write_text(
                "import 'ai';\n"
                "import 'agents/observability/ai';\n"
                "import 'agents/models/ai-sdk';\n"
                "import 'node:path';\n"
                "import 'node:fs/promises';\n"
                "import 'missing-package';\n",
                encoding="utf-8",
            )
            (worker / "src/agents/observability/ai.ts").write_text("export {};", encoding="utf-8")
            (worker / "src/agents/models/ai-sdk.ts").write_text("export {};", encoding="utf-8")
            paths = [
                "worker/src/index.ts",
                "worker/src/agents/observability/ai.ts",
                "worker/src/agents/models/ai-sdk.ts",
                "worker/package.json",
                "worker/tsconfig.json",
            ]
            edges = build_dependency_edges(root, [{"path": path} for path in paths])
            by_reference = {edge["reference"]: edge for edge in edges}

            self.assertEqual(by_reference["ai"]["kind"], "external")
            self.assertEqual(by_reference["ai"]["resolution_reason"], "declared_package_dependency")
            self.assertEqual(by_reference["agents/observability/ai"]["target"],
                             "worker/src/agents/observability/ai.ts")
            self.assertEqual(by_reference["agents/models/ai-sdk"]["target"],
                             "worker/src/agents/models/ai-sdk.ts")
            self.assertEqual(by_reference["node:path"]["kind"], "builtin")
            self.assertEqual(by_reference["node:fs/promises"]["kind"], "builtin")
            self.assertEqual(by_reference["missing-package"]["resolution_reason"],
                             "unclassified_bare_specifier")

    def test_markdown_explains_unresolved_import_reasons(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            edges = [{
                "source": "src/index.ts", "reference": "alias/missing",
                "target": None, "line": 3, "resolved": False,
                "resolver": "js-ts-lexer", "kind": "unresolved",
                "resolution_reason": "alias_target_not_found",
            }]
            report = build_report(root, [], [], edges)
            markdown = to_markdown(report)
            self.assertIn("Dependency classification", markdown)
            self.assertIn("configured alias matched, but its target was not found", markdown)
            self.assertIn("src/index.ts:3", markdown)


if __name__ == "__main__":
    unittest.main()
