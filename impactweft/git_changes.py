"""Safe, read-only Git changed-path discovery."""
import os
import subprocess
from pathlib import Path


def _git(root: Path, *args: str) -> list[str]:
    env = os.environ.copy()
    env.update({
        "GIT_OPTIONAL_LOCKS": "0",
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_PAGER": "cat",
    })
    command = ["git", "-c", "core.fsmonitor=false", "-C", str(root), *args]
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=20, env=env, check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError(f"could not inspect Git changes: {exc}") from exc
    if result.returncode:
        message = result.stderr.strip() or "not a Git working tree"
        raise ValueError(f"Git change discovery failed: {message}")
    return [value for value in result.stdout.split(chr(0)) if value]


def collect_changed_paths(root: Path, base: str | None = None) -> list[str]:
    """Return staged, unstaged, deleted, and untracked paths."""
    root = root.resolve()
    if not root.is_dir():
        raise ValueError(f"repository path is not a directory: {root}")
    diff_args = [
        "diff", "--no-ext-diff", "--no-textconv", "--name-only", "-z",
        "--diff-filter=ACDMRTUXB",
    ]
    if base:
        changed = _git(root, *diff_args, base)
    else:
        changed = _git(root, *diff_args)
        changed.extend(_git(root, *diff_args[:1], "--cached", *diff_args[1:]))
    changed.extend(_git(root, "ls-files", "--others", "--exclude-standard", "-z"))
    if any(Path(value).is_absolute() or ".." in Path(value).parts for value in changed):
        raise ValueError("Git returned a path outside the repository")
    return sorted({
        Path(value).as_posix().removeprefix("./")
        for value in changed if value
    })
