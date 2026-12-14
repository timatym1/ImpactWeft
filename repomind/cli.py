"""Command-line interface."""
import argparse
import sys
from pathlib import Path

from repomind.imports import build_dependency_edges
from repomind.report import build_report, write_reports
from repomind.scanner import detect_stack, scan_repository


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="repomind",
        description="Analyze a local repository and write JSON/Markdown reports."
    )
    parser.add_argument("path", nargs="?", default=".", help="Repository directory (default: current directory)")
    parser.add_argument("-o", "--output", default="repomind-output", help="Output directory")
    parser.add_argument("--max-files", type=int, default=20_000, help="Maximum files to inspect")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = make_parser().parse_args(argv)
    root = Path(args.path).expanduser()
    try:
        files = scan_repository(root, max_files=args.max_files)
        resolved_root = root.resolve()
        stack = detect_stack(resolved_root, files)
        edges = build_dependency_edges(resolved_root, files)
        report = build_report(resolved_root, files, stack, edges)
        json_path, md_path = write_reports(report, Path(args.output))
    except (OSError, ValueError) as exc:
        print(f"RepoMind error: {exc}", file=sys.stderr)
        return 2
    print(f"Scanned {len(files)} files.")
    print(f"Detected stack: {', '.join(stack) if stack else 'none'}")
    print(f"Reports: {json_path} and {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
