"""Command-line interface."""
import argparse
import sys
from pathlib import Path

from impactweft import __version__
from impactweft.git_changes import collect_changed_paths
from impactweft.graph import write_dot
from impactweft.impact import analyze_change_impact
from impactweft.imports import build_dependency_edges
from impactweft.report import build_report, write_reports
from impactweft.scanner import detect_stack, scan_repository


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="impactweft",
        description="Trace local dependencies and explain change impact with source-line evidence."
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("path", nargs="?", default=".", help="Repository directory")
    parser.add_argument("-o", "--output", default="impactweft-output", help="Report output directory")
    parser.add_argument("--max-files", type=int, default=20_000, help="Maximum files to inspect")
    parser.add_argument("--changed", action="append", default=[], help="Changed relative path; repeatable")
    parser.add_argument("--git-diff", action="store_true", help="Read changed paths from the Git worktree")
    parser.add_argument("--base", help="Compare Git worktree against this ref (requires --git-diff)")
    parser.add_argument("--graph-dot", help="Write resolved dependency graph as Graphviz DOT")
    return parser


def _normalize_explicit_paths(values: list[str]) -> list[str]:
    normalized = []
    for value in values:
        candidate = Path(value)
        if candidate.is_absolute() or ".." in candidate.parts:
            raise ValueError(f"changed path must stay inside repository: {value}")
        normalized.append(candidate.as_posix().removeprefix("./"))
    return sorted(set(normalized))


def main(argv: list[str] | None = None) -> int:
    args = make_parser().parse_args(argv)
    root = Path(args.path).expanduser()
    try:
        if args.base and not args.git_diff:
            raise ValueError("--base requires --git-diff")
        files = scan_repository(root, max_files=args.max_files)
        resolved_root = root.resolve()
        explicit = _normalize_explicit_paths(args.changed)
        known_paths = {item["path"] for item in files}
        unknown = sorted(set(explicit) - known_paths)
        if unknown:
            raise ValueError(f"changed path(s) not found in scanned files: {', '.join(unknown)}")
        git_paths = collect_changed_paths(resolved_root, args.base) if args.git_diff else []
        changed = sorted(set(explicit) | set(git_paths))
        stack = detect_stack(resolved_root, files)
        edges = build_dependency_edges(resolved_root, files)
        impact = analyze_change_impact(changed, edges, known_paths) if args.changed or args.git_diff else None
        report = build_report(resolved_root, files, stack, edges, impact=impact)
        json_path, md_path = write_reports(report, Path(args.output))
        dot_path = write_dot(files, edges, Path(args.graph_dot)) if args.graph_dot else None
    except (OSError, ValueError) as exc:
        print(f"ImpactWeft error: {exc}", file=sys.stderr)
        return 2
    print(f"Scanned {len(files)} files.")
    print(f"Detected stack: {', '.join(stack) if stack else 'none'}")
    if impact is not None:
        print(f"Change impact: {impact['affected_files']} dependent file(s) found.")
    print(f"Reports: {json_path} and {md_path}")
    if dot_path:
        print(f"Dependency graph: {dot_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
