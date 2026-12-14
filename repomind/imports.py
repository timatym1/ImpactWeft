"""Conservative import/reference extraction for Python and JS/TS."""
import ast
import re
from pathlib import Path

JS_IMPORT = re.compile(
    r"""(?:import\s+(?:[\w*\s{},]+\s+from\s+)?|export\s+[\w*\s{},]+\s+from\s+|require\()\s*['"]([^'"]+)['"]"""
)


def extract_imports(path: Path, relative_path: str) -> list[str]:
    try:
        source = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    suffix = path.suffix.lower()
    if suffix in {".py", ".pyi"}:
        try:
            tree = ast.parse(source)
        except SyntaxError:
            return []
        found = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                found.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                found.append("." * node.level + node.module)
        return sorted(set(found))
    if suffix in {".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx"}:
        return sorted(set(JS_IMPORT.findall(source)))
    return []


def build_dependency_edges(root: Path, scanned_files: list[dict]) -> list[dict]:
    known = {item["path"] for item in scanned_files}
    edges = []
    for item in scanned_files:
        rel = item["path"]
        for ref in extract_imports(root / rel, rel):
            target = None
            if ref.startswith(".") and Path(rel).suffix.lower() not in {".py", ".pyi"}:
                base = (Path(rel).parent / ref).as_posix()
                candidates = [
                    base,
                    *(base + ext for ext in (".ts", ".tsx", ".js", ".jsx")),
                    *(base + "/index" + ext for ext in (".ts", ".tsx", ".js", ".jsx"))
                ]
                target = next((candidate for candidate in candidates if candidate in known), None)
            edges.append({
                "source": rel, "reference": ref, "target": target,
                "resolved": target is not None
            })
    return edges
