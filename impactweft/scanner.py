"""Bounded, local-only repository file scanner."""
import json
from pathlib import Path, PurePosixPath
from typing import Iterable

DEFAULT_IGNORES = {
    ".git", ".hg", ".svn", ".venv", "venv", "node_modules",
    "__pycache__", ".mypy_cache", ".pytest_cache", "dist", "build",
    "coverage", ".next", ".turbo", "vendor"
}
LANGUAGES = {
    ".py": "Python", ".pyi": "Python", ".js": "JavaScript",
    ".jsx": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript",
    ".ts": "TypeScript", ".tsx": "TypeScript", ".mts": "TypeScript", ".cts": "TypeScript", ".java": "Java",
    ".go": "Go", ".rs": "Rust", ".rb": "Ruby", ".php": "PHP",
    ".cs": "C#", ".cpp": "C++", ".c": "C", ".h": "C/C++",
    ".swift": "Swift", ".kt": "Kotlin", ".kts": "Kotlin",
    ".sh": "Shell", ".sql": "SQL", ".html": "HTML", ".css": "CSS",
    ".scss": "SCSS", ".md": "Markdown", ".yml": "YAML",
    ".yaml": "YAML", ".json": "JSON", ".jsonc": "JSON",
    ".toml": "TOML"
}
MAX_FILE_BYTES = 1_000_000


def scan_repository(root: Path, max_files: int = 20_000) -> list[dict]:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(str(root))
    if max_files < 1:
        raise ValueError("max_files must be positive")
    results = []
    for path in sorted(root.rglob("*")):
        rel_path = path.relative_to(root)
        if any(part in DEFAULT_IGNORES or part.startswith(".") for part in rel_path.parts):
            continue
        if path.is_symlink() or not path.is_file():
            continue
        try:
            size = path.stat().st_size
            if size > MAX_FILE_BYTES:
                continue
            path.read_bytes()
        except OSError:
            continue
        results.append({
            "path": rel_path.as_posix(),
            "size_bytes": size,
            "language": LANGUAGES.get(path.suffix.lower(), "Other")
        })
        if len(results) >= max_files:
            break
    return results


def _package_manifests(root: Path, files: Iterable[dict]) -> list[tuple[str, dict]]:
    manifests = []
    for item in files:
        path = PurePosixPath(item["path"])
        if path.name != "package.json":
            continue
        try:
            data = json.loads((root / item["path"]).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            continue
        if isinstance(data, dict):
            manifests.append((path.parent.as_posix(), data))
    return manifests


def _scoped_label(label: str, directory: str) -> str:
    return label if directory == "." else f"{label} ({directory})"


def detect_stack(root: Path, files: Iterable[dict]) -> list[str]:
    items = list(files)
    names = {item["path"].lower() for item in items}
    stack = []
    manifests = _package_manifests(root, items)

    for directory, manifest in manifests:
        stack.append(_scoped_label("Node.js", directory))
        dependencies = set()
        for key in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
            values = manifest.get(key, {})
            if isinstance(values, dict):
                dependencies.update(values)
        frameworks = (
            ("next", "Next.js"), ("react", "React"), ("vue", "Vue"),
            ("svelte", "Svelte"), ("@angular/core", "Angular"),
            ("express", "Express"), ("hono", "Hono"), ("vite", "Vite"),
        )
        for package, label in frameworks:
            if package in dependencies:
                stack.append(_scoped_label(label, directory))

    marker_labels = (
        ("pyproject.toml", "Python / pyproject"),
        ("requirements.txt", "Python / pip"),
        ("poetry.lock", "Python / Poetry"),
        ("pnpm-lock.yaml", "pnpm"),
        ("yarn.lock", "Yarn"),
        ("package-lock.json", "npm"),
        ("cargo.toml", "Rust / Cargo"),
        ("go.mod", "Go modules"),
        ("pom.xml", "Java / Maven"),
        ("build.gradle", "Gradle"),
        ("composer.json", "PHP / Composer"),
        ("gemfile", "Ruby / Bundler"),
        ("dockerfile", "Docker"),
    )
    for marker, label in marker_labels:
        for name in sorted(names):
            if PurePosixPath(name).name == marker:
                directory = PurePosixPath(name).parent.as_posix()
                stack.append(_scoped_label(label, directory))

    for name in sorted(names):
        path = PurePosixPath(name)
        if path.name in {"tsconfig.json", "jsconfig.json"}:
            stack.append(_scoped_label("TypeScript" if path.name == "tsconfig.json" else "JavaScript", path.parent.as_posix()))
        if path.name in {"wrangler.toml", "wrangler.json", "wrangler.jsonc"}:
            stack.append(_scoped_label("Cloudflare Workers", path.parent.as_posix()))

    if any(item["language"] == "TypeScript" for item in items) and not any(
        label.startswith("TypeScript") for label in stack
    ):
        stack.append("TypeScript")
    return list(dict.fromkeys(stack))
