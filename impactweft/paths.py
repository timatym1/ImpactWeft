"""Repository root detection and safe, forgiving changed-file resolution."""
from difflib import get_close_matches
from pathlib import Path

ROOT_MARKERS = (".git", "pyproject.toml", "package.json", "Cargo.toml", "go.mod")


def find_repository_root(start: Path) -> Path:
    """Find the nearest project root, preferring Git metadata."""
    current = start.expanduser().resolve()
    if current.is_file():
        current = current.parent
    for parent in (current, *current.parents):
        if (parent / ".git").exists():
            return parent
    for parent in (current, *current.parents):
        if any((parent / marker).exists() for marker in ROOT_MARKERS[1:]):
            return parent
    return current


def _inside(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def resolve_changed_paths(values: list[str], root: Path, files: list[dict]) -> list[str]:
    """Resolve exact paths, cwd-relative paths, and unique basenames safely."""
    root = root.resolve()
    known = {item["path"] for item in files}
    resolved = set()
    for raw in values:
        portable = raw.replace("\\", "/")
        candidate = Path(portable).expanduser()
        if candidate.is_absolute():
            absolute = candidate.resolve()
            if not _inside(absolute, root):
                raise ValueError(f"changed path must stay inside repository: {raw}")
            relative = absolute.relative_to(root).as_posix()
            if relative in known:
                resolved.add(relative)
                continue
        else:
            cleaned = portable.removeprefix("./")
            if ".." in Path(cleaned).parts:
                raise ValueError(f"changed path must stay inside repository: {raw}")
            cwd_candidate = (Path.cwd() / cleaned).resolve()
            if _inside(cwd_candidate, root):
                cwd_relative = cwd_candidate.relative_to(root).as_posix()
                if cwd_relative in known:
                    resolved.add(cwd_relative)
                    continue
            if cleaned in known:
                resolved.add(cleaned)
                continue
            matches = sorted(path for path in known if path.endswith("/" + cleaned) or Path(path).name == cleaned)
            if len(matches) == 1:
                resolved.add(matches[0])
                continue
            if len(matches) > 1:
                raise ValueError(f"ambiguous file '{raw}'; matches: {', '.join(matches[:8])}")
        suggestions = get_close_matches(portable, sorted(known), n=3, cutoff=0.45)
        hint = f". Did you mean: {', '.join(suggestions)}?" if suggestions else ""
        raise ValueError(f"changed path(s) not found in scanned files: {raw}{hint}")
    return sorted(resolved)
