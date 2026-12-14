"""Token-based JavaScript and TypeScript import discovery and path resolution."""
import json
import re
from pathlib import Path, PurePosixPath


JS_EXTENSIONS = (".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs")
NODE_BUILTINS = {
    "assert", "async_hooks", "buffer", "child_process", "cluster", "console",
    "constants", "crypto", "dgram", "diagnostics_channel", "dns", "domain",
    "events", "fs", "http", "http2", "https", "module", "net", "os", "path",
    "perf_hooks", "process", "punycode", "querystring", "readline", "repl",
    "stream", "string_decoder", "sys", "timers", "tls", "trace_events",
    "tty", "url", "util", "v8", "vm", "wasi", "worker_threads", "zlib"
}
_TOKEN = re.compile(r"[A-Za-z_$][\w$]*")


def _tokens(source: str):
    """Yield (kind, value, offset, line), skipping comments and template literals."""
    i = 0
    line = 1
    size = len(source)
    while i < size:
        char = source[i]
        if char.isspace():
            line += char == "\n"
            i += 1
            continue
        if source.startswith("//", i):
            end = source.find("\n", i)
            i = size if end < 0 else end
            continue
        if source.startswith("/*", i):
            end = source.find("*/", i + 2)
            chunk = source[i:] if end < 0 else source[i:end + 2]
            line += chunk.count("\n")
            i = size if end < 0 else end + 2
            continue
        if char in ("'", '"'):
            start, quote, token_line = i, char, line
            i += 1
            value = []
            while i < size and source[i] != quote:
                if source[i] == "\\" and i + 1 < size:
                    value.append(source[i + 1])
                    i += 2
                    continue
                if source[i] == "\n":
                    line += 1
                value.append(source[i])
                i += 1
            i += i < size
            yield ("string", "".join(value), start, token_line)
            continue
        if char == "`":
            i += 1
            while i < size:
                if source[i] == "\\":
                    i += 2
                elif source[i] == "`":
                    i += 1
                    break
                else:
                    line += source[i] == "\n"
                    i += 1
            continue
        match = _TOKEN.match(source, i)
        if match:
            yield ("name", match.group(), i, line)
            i = match.end()
            continue
        yield ("punct", char, i, line)
        i += 1


def extract_js_imports(source: str) -> list[tuple[str, int]]:
    """Find supported literal imports; this is not a full ECMAScript parser."""
    tokens = list(_tokens(source))
    found = []
    for index, token in enumerate(tokens):
        if token[0] != "string" or index == 0:
            continue
        previous = tokens[index - 1][1]
        before = tokens[index - 2][1] if index > 1 else ""
        if previous == "(" and before in {"import", "require"}:
            if index > 2 and tokens[index - 3][1] in {".", "?"}:
                continue
            found.append((token[1], token[3]))
            continue
        if previous == "import":
            found.append((token[1], token[3]))
            continue
        if previous != "from":
            continue
        for prior in reversed(tokens[max(0, index - 32):index - 1]):
            if prior[1] == ";":
                break
            if prior[1] in {"import", "export"}:
                found.append((token[1], token[3]))
                break
            if token[3] - prior[3] > 4:
                break
    return found


def _read_config(path: Path) -> dict:
    try:
        raw = path.read_text(encoding="utf-8")
        raw = re.sub(r"/\*.*?\*/", "", raw, flags=re.S)
        raw = re.sub(r"(?m)^\s*//.*$", "", raw)
        raw = re.sub(r",\s*([}\]])", r"\1", raw)
        data = json.loads(raw)
        return data.get("compilerOptions", {}) if isinstance(data, dict) else {}
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return {}


def _config_for(root: Path, relative_path: str) -> tuple[Path, dict] | None:
    parent = (root / relative_path).parent
    try:
        parent.relative_to(root)
    except ValueError:
        return None
    current = parent
    while True:
        for name in ("tsconfig.json", "jsconfig.json"):
            config = current / name
            if config.is_file() and not config.is_symlink():
                return config.parent, _read_config(config)
        if current == root:
            break
        if root not in current.parents:
            break
        current = current.parent
    return None


def _candidates(base: str, known: set[str]) -> str | None:
    normalized = PurePosixPath(base).as_posix()
    suffixes = ("", *JS_EXTENSIONS, ".d.ts")
    candidates = [normalized + suffix for suffix in suffixes]
    candidates.extend(normalized.rstrip("/") + "/index" + suffix for suffix in JS_EXTENSIONS)
    return next((item for item in candidates if item in known), None)


def _inside_root(path: Path, root: Path) -> str | None:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except (OSError, ValueError):
        return None


def _matches_paths(reference: str, paths: dict) -> list[str]:
    matches = []
    for pattern, destinations in paths.items():
        if not isinstance(pattern, str) or not isinstance(destinations, list):
            continue
        if "*" in pattern:
            prefix, suffix = pattern.split("*", 1)
            if not reference.startswith(prefix) or not reference.endswith(suffix):
                continue
            middle = reference[len(prefix):len(reference) - len(suffix) if suffix else None]
        elif reference == pattern:
            middle = None
        else:
            continue
        matches.extend(
            destination.replace("*", middle or "")
            for destination in destinations if isinstance(destination, str)
        )
    return matches


def resolve_js_reference_details(
    root: Path, relative_path: str, reference: str, known: set[str],
    package_names: set[str] | None = None
) -> tuple[str | None, str, str]:
    """Return target, classification, and an explainable resolution reason."""
    root = root.resolve()
    if not reference:
        return None, "unresolved", "empty_specifier"
    builtin = reference.removeprefix("node:").split("/", 1)[0]
    if reference.startswith("node:") or builtin in NODE_BUILTINS:
        return None, "builtin", "node_builtin"
    if reference.startswith((".", "/")):
        base = (PurePosixPath(relative_path).parent / reference).as_posix()
        target = _candidates(base, known)
        return (target, "local", "resolved_relative") if target else (
            None, "unresolved", "local_target_not_found"
        )

    config = _config_for(root, relative_path)
    alias_matched = False
    if config:
        config_dir, options = config
        paths = options.get("paths", {})
        if not isinstance(paths, dict):
            paths = {}
        destinations = _matches_paths(reference, paths)
        alias_matched = bool(destinations)
        base_url = options.get("baseUrl", ".")
        if not isinstance(base_url, str):
            base_url = "."
        base_root = (config_dir / base_url).resolve()
        if _inside_root(base_root, root) is None:
            return None, "unresolved", "base_url_outside_repository"
        for destination in destinations:
            relative = _inside_root(base_root / destination, root)
            if relative is not None:
                target = _candidates(relative, known)
                if target:
                    return target, "local", "resolved_tsconfig_alias"
        if options.get("baseUrl"):
            relative = _inside_root(base_root / reference, root)
            if relative is not None:
                target = _candidates(relative, known)
                if target:
                    return target, "local", "resolved_base_url"

    if alias_matched:
        return None, "unresolved", "alias_target_not_found"
    package_name = reference.split("/", 2)[0]
    if reference.startswith("@"):
        package_name = "/".join(reference.split("/")[:2])
    if package_names and package_name in package_names:
        return None, "external", "declared_package_dependency"
    return None, "unresolved", "unclassified_bare_specifier"


def resolve_js_reference(
    root: Path, relative_path: str, reference: str, known: set[str]
) -> str | None:
    """Compatibility wrapper returning only a resolved local target."""
    target, _, _ = resolve_js_reference_details(root, relative_path, reference, known)
    return target
