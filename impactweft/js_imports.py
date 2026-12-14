"""Syntax-aware JavaScript and TypeScript import extraction and resolution."""
import ast
import json
import re
from pathlib import Path, PurePosixPath

from tree_sitter import Language, Parser
import tree_sitter_javascript
import tree_sitter_typescript

JS_SUFFIXES = {".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".mts", ".cts"}
RESOLVER = "js-ts-tree-sitter"


def _parser_for(suffix: str) -> Parser:
    if suffix in {".ts", ".mts"}:
        language = Language(tree_sitter_typescript.language_typescript())
    elif suffix == ".tsx":
        language = Language(tree_sitter_typescript.language_tsx())
    else:
        language = Language(tree_sitter_javascript.language())
    return Parser(language)


def _string_value(node) -> str | None:
    raw = node.text.decode("utf-8", errors="replace")
    if not raw or raw[0] not in {"'", '"', chr(96)}:
        return None
    if raw[0] == chr(96):
        body = raw[1:-1]
        return body if "$" + "{" not in body else None
    try:
        value = ast.literal_eval(raw)
        return value if isinstance(value, str) else None
    except (SyntaxError, ValueError):
        return raw[1:-1]


def extract_js_imports(source: str, suffix: str) -> list[tuple[str, int]]:
    """Return static module references and source lines from a syntax tree."""
    tree = _parser_for(suffix).parse(source.encode("utf-8"))
    found = set()
    stack = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type in {"import_statement", "export_statement"}:
            candidate = node.child_by_field_name("source")
            if candidate is None:
                candidate = next(
                    (child for child in node.named_children
                     if child.type in {"string", "template_string"}), None
                )
            value = _string_value(candidate) if candidate is not None else None
            if value:
                found.add((value, node.start_point.row + 1))
        elif node.type == "call_expression":
            function = node.child_by_field_name("function")
            arguments = node.child_by_field_name("arguments")
            function_text = function.text.decode("utf-8") if function else ""
            if function_text in {"require", "import"} and arguments:
                candidate = next(
                    (child for child in arguments.named_children
                     if child.type in {"string", "template_string"}), None
                )
                value = _string_value(candidate) if candidate is not None else None
                if value:
                    found.add((value, node.start_point.row + 1))
        stack.extend(reversed(node.named_children))
    return sorted(found)


def _strip_json_comments(text: str) -> str:
    """Remove JSONC comments without treating comment markers inside strings as syntax."""
    output = []
    index = 0
    quoted = False
    escaped = False
    while index < len(text):
        char = text[index]
        if quoted:
            output.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
            index += 1
        elif char == '"':
            quoted = True
            output.append(char)
            index += 1
        elif text.startswith("//", index):
            end = text.find("\n", index)
            index = len(text) if end < 0 else end
        elif text.startswith("/*", index):
            end = text.find("*/", index + 2)
            index = len(text) if end < 0 else end + 2
        else:
            output.append(char)
            index += 1
    return re.sub(r",\s*([}\]])", r"\1", "".join(output))


def _nearest_config(root: Path, relative_path: str) -> tuple[Path, dict] | None:
    parent = PurePosixPath(relative_path).parent
    directories = [parent, *parent.parents]
    for directory in directories:
        base = root.joinpath(*directory.parts) if directory.parts != (".",) else root
        for filename in ("tsconfig.json", "jsconfig.json"):
            config_path = base / filename
            if not config_path.is_file():
                continue
            try:
                data = json.loads(_strip_json_comments(
                    config_path.read_text(encoding="utf-8")
                ))
                options = data.get("compilerOptions", {})
                if isinstance(options, dict):
                    return config_path, options
            except (OSError, UnicodeDecodeError, json.JSONDecodeError):
                continue
    return None


def _alias_bases(root: Path, relative_path: str, reference: str) -> list[Path]:
    config = _nearest_config(root, relative_path)
    if not config:
        return []
    config_path, options = config
    base_value = options.get("baseUrl", ".")
    if not isinstance(base_value, str):
        base_value = "."
    base_url = (config_path.parent / base_value).resolve()
    paths = options.get("paths", {})
    if not isinstance(paths, dict):
        return []
    candidates = []
    for pattern, targets in paths.items():
        if not isinstance(pattern, str) or not isinstance(targets, list):
            continue
        if "*" in pattern:
            prefix, suffix = pattern.split("*", 1)
            if not reference.startswith(prefix) or not reference.endswith(suffix):
                continue
            wildcard = reference[len(prefix):len(reference) - len(suffix) if suffix else None]
        elif pattern == reference:
            wildcard = ""
        else:
            continue
        for target in targets:
            if isinstance(target, str):
                mapped = target.replace("*", wildcard)
                candidate = (base_url / mapped).resolve()
                try:
                    candidate.relative_to(root.resolve())
                except ValueError:
                    continue
                candidates.append(candidate)
    return candidates


def _file_candidates(base: Path, root: Path, known: set[str]) -> list[str]:
    relative = base.relative_to(root).as_posix()
    suffixes = (".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs")
    candidates = [relative]
    if not base.suffix:
        candidates.extend(relative + suffix for suffix in suffixes)
        candidates.extend(f"{relative}/index{suffix}" for suffix in suffixes)
    elif base.suffix in {".js", ".jsx", ".mjs", ".cjs"}:
        stem = relative[:-len(base.suffix)]
        candidates.extend(stem + suffix for suffix in suffixes)
    return candidates


def resolve_js_reference(
    root: Path, relative_path: str, reference: str, known: set[str]
) -> tuple[str | None, str]:
    """Resolve relative imports and configured tsconfig/jsconfig path aliases."""
    source_dir = (root / relative_path).parent
    if reference.startswith("."):
        bases = [source_dir / reference]
        resolver = RESOLVER
    else:
        bases = _alias_bases(root, relative_path, reference)
        resolver = "tsconfig-paths"
    for base in bases:
        try:
            candidates = _file_candidates(base, root, known)
        except ValueError:
            continue
        for candidate in candidates:
            if candidate in known:
                return candidate, resolver
    return None, resolver


def build_js_edges(root: Path, relative_path: str, source: str, known: set[str]) -> list[dict]:
    edges = []
    for reference, line in extract_js_imports(source, PurePosixPath(relative_path).suffix.lower()):
        target, resolver = resolve_js_reference(root, relative_path, reference, known)
        edges.append({
            "source": relative_path, "reference": reference, "target": target,
            "line": line, "resolved": target is not None, "resolver": resolver
        })
    return edges
