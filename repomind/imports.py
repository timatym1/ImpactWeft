"""Static import extraction and conservative local module resolution."""
import ast
import re
from pathlib import Path, PurePosixPath

JS_IMPORT = re.compile(
    r"""(?:import\s+(?:[\w*\s{},]+\s+from\s+)?|export\s+[\w*\s{},]+\s+from\s+|require\()\s*['"]([^'"]+)['"]"""
)
PYTHON_SUFFIXES = {".py", ".pyi"}
JS_SUFFIXES = {".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx"}


def _read_source(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def _python_tree(source: str):
    try:
        return ast.parse(source)
    except SyntaxError:
        return None


def extract_imports(path: Path, relative_path: str) -> list[str]:
    """Extract module references without importing or executing project code."""
    source = _read_source(path)
    suffix = path.suffix.lower()
    if suffix in PYTHON_SUFFIXES:
        tree = _python_tree(source)
        if tree is None:
            return []
        found = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                found.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                found.append("." * node.level + (node.module or ""))
        return sorted({item for item in found if item})
    if suffix in JS_SUFFIXES:
        return sorted(set(JS_IMPORT.findall(source)))
    return []


def _module_index(known: set[str]) -> dict[str, str]:
    candidates = {}
    for rel in known:
        path = PurePosixPath(rel)
        if path.suffix.lower() not in PYTHON_SUFFIXES:
            continue
        parts = list(path.with_suffix("").parts)
        is_package = parts[-1] == "__init__"
        if is_package:
            parts.pop()
        if not parts:
            continue
        module = ".".join(parts)
        current = candidates.get(module)
        priority = (0 if is_package else 1) if path.suffix == ".py" else (2 if is_package else 3)
        if current is None or priority < current[0]:
            candidates[module] = (priority, rel)
    return {module: value[1] for module, value in candidates.items()}


def _package_parts(relative_path: str, known: set[str]) -> list[str]:
    parents = PurePosixPath(relative_path).parts[:-1]
    package = []
    for index, part in enumerate(parents):
        prefix = "/".join(parents[:index + 1])
        if f"{prefix}/__init__.py" not in known and f"{prefix}/__init__.pyi" not in known:
            break
        package.append(part)
    return package


def _python_specs(source: str):
    tree = _python_tree(source)
    if tree is None:
        return []
    specs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                specs.append(("import", alias.name, 0, [], node.lineno))
        elif isinstance(node, ast.ImportFrom):
            names = [alias.name for alias in node.names if alias.name != "*"]
            reference = "." * node.level + (node.module or "")
            specs.append(("from", reference, node.level, names, node.lineno))
    return specs


def _module_targets(parts: list[str], reference: str, line: int,
                    modules: dict[str, str]) -> list[tuple[str, str, int]]:
    targets = []
    for index in range(1, len(parts) + 1):
        target = modules.get(".".join(parts[:index]))
        if target:
            targets.append((reference, target, line))
    return targets


def _python_targets(relative_path: str, spec: tuple, known: set[str],
                    modules: dict[str, str]) -> list[tuple[str, str | None, int]]:
    kind, reference, level, names, line = spec
    if kind == "import":
        return _module_targets(reference.split("."), reference, line, modules) or [
            (reference, None, line)
        ]

    module_name = reference.lstrip(".")
    if level:
        package = _package_parts(relative_path, known)
        if level > len(package):
            return [(reference, None, line)]
        keep = len(package) - level + 1
        parts = package[:keep] + (module_name.split(".") if module_name else [])
    else:
        parts = module_name.split(".") if module_name else []
    targets = _module_targets(parts, reference, line, modules) if parts else []
    for name in names:
        child_parts = parts + [name]
        if ".".join(child_parts) in modules:
            targets.extend(_module_targets(child_parts, f"{reference}:{name}", line, modules))
    unique = {(ref, target, number) for ref, target, number in targets}
    return sorted(unique) or [(reference, None, line)]


def _resolve_js_reference(relative_path: str, reference: str, known: set[str]) -> str | None:
    if not reference.startswith("."):
        return None
    base = (PurePosixPath(relative_path).parent / reference).as_posix()
    candidates = [
        base,
        *(base + ext for ext in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs")),
        *(base + "/index" + ext for ext in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs")),
    ]
    return next((candidate for candidate in candidates if candidate in known), None)


def build_dependency_edges(root: Path, scanned_files: list[dict]) -> list[dict]:
    """Resolve supported local Python and JS/TS imports to scanned source files."""
    known = {item["path"] for item in scanned_files}
    modules = _module_index(known)
    edges = []
    for item in scanned_files:
        rel = item["path"]
        suffix = PurePosixPath(rel).suffix.lower()
        source = _read_source(root / rel)
        if suffix in PYTHON_SUFFIXES:
            for spec in _python_specs(source):
                for reference, target, line in _python_targets(rel, spec, known, modules):
                    edges.append({
                        "source": rel, "reference": reference, "target": target,
                        "line": line, "resolved": target is not None,
                        "resolver": "python-ast"
                    })
        elif suffix in JS_SUFFIXES:
            for match in JS_IMPORT.finditer(source):
                reference = match.group(1)
                target = _resolve_js_reference(rel, reference, known)
                edges.append({
                    "source": rel, "reference": reference, "target": target,
                    "line": source.count("\n", 0, match.start()) + 1,
                    "resolved": target is not None, "resolver": "js-ts-regex"
                })
    return edges
