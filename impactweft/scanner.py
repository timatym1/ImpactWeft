"""Bounded, local-only repository file scanner."""
from pathlib import Path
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
    ".yaml": "YAML", ".json": "JSON", ".toml": "TOML"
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


def detect_stack(root: Path, files: Iterable[dict]) -> list[str]:
    names = {item["path"].lower() for item in files}
    markers = [
        ("pyproject.toml", "Python / pyproject"),
        ("requirements.txt", "Python / pip"),
        ("poetry.lock", "Python / Poetry"),
        ("package.json", "Node.js"),
        ("pnpm-lock.yaml", "pnpm"),
        ("yarn.lock", "Yarn"),
        ("package-lock.json", "npm"),
        ("cargo.toml", "Rust / Cargo"),
        ("go.mod", "Go modules"),
        ("pom.xml", "Java / Maven"),
        ("build.gradle", "Gradle"),
        ("composer.json", "PHP / Composer"),
        ("gemfile", "Ruby / Bundler"),
        ("dockerfile", "Docker")
    ]
    stack = [label for marker, label in markers if marker in names]
    if "tsconfig.json" in names:
        stack.append("TypeScript")
    if any(name in names for name in ("next.config.js", "next.config.ts", "next.config.mjs")):
        stack.append("Next.js")
    return stack
