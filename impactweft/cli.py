"""Command-line interface."""
import argparse
import html
import os
import sys
import webbrowser
from pathlib import Path

from impactweft import __version__
from impactweft.git_changes import collect_changed_paths
from impactweft.graph import write_dot
from impactweft.html_report import write_html
from impactweft.impact import analyze_change_impact
from impactweft.imports import build_dependency_edges
from impactweft.paths import find_repository_root, resolve_changed_paths
from impactweft.report import build_report, write_reports
from impactweft.risk import assess_impact
from impactweft.scanner import detect_stack, scan_repository
from impactweft.terminal import render_summary


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="impactweft",
        description="Trace local dependencies and explain change impact with source-line evidence.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("targets", nargs="*", help="Optional repository directory and/or changed file paths")
    parser.add_argument("-o", "--output", help="Write Markdown and JSON reports to this directory")
    parser.add_argument("--max-files", type=int, default=20_000, help="Maximum files to inspect")
    parser.add_argument("--changed", action="append", default=[], help="Changed path; repeatable (legacy syntax)")
    parser.add_argument("--git-diff", action="store_true", help="Read changed paths from the Git worktree")
    parser.add_argument("--base", help="Compare Git worktree against this ref")
    parser.add_argument("--graph-dot", help="Write resolved dependency graph as Graphviz DOT")
    parser.add_argument("--html", nargs="?", const="impactweft-impact.html", help="Write a standalone interactive HTML report")
    parser.add_argument("--view", action="store_true", help="Generate and open the HTML impact report")
    parser.add_argument("--format", choices=("terminal", "github-pr"), default="terminal",
                        help="Output format; github-pr writes a GitHub Actions summary and annotations")
    return parser


def _targets_and_root(targets: list[str]) -> tuple[Path, list[str], bool]:
    if targets and Path(targets[0]).expanduser().is_dir():
        return Path(targets[0]).expanduser(), targets[1:], False
    if targets:
        return find_repository_root(Path.cwd()), targets, False
    return find_repository_root(Path.cwd()), [], True


def _github_summary(report: dict) -> None:
    impact = report.get("change_impact") or {}
    risk = impact.get("risk", {})
    lines = [
        "## ImpactWeft change impact",
        f"- Changed files: {', '.join(impact.get('changed_files', [])) or 'None'}",
        f"- Affected files: **{impact.get('affected_files', 0)}**",
        f"- Risk: **{risk.get('level', 'N/A')}**",
        f"- Production dependents: {risk.get('production_count', 0)}",
        f"- Test dependents: {risk.get('test_count', 0)}",
        f"- Suggested tests: `{risk.get('suggested_test_command', 'N/A')}`",
        "",
    ]
    for proof in impact.get("impact_evidence", []):
        safe_path = html.escape(proof['file'].replace(chr(10), ' ').replace(chr(13), ' '))
        lines.append(f"- `{safe_path}` (depth {proof['depth']})")
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as stream:
            stream.write("\n".join(lines) + "\n")
    else:
        print("\n".join(lines))
    for proof in impact.get("impact_evidence", []):
        if proof["depth"] == 1:
            safe_path = proof['file'].replace('%', '%25').replace(chr(13), '%0D').replace(chr(10), '%0A').replace(':', '%3A').replace(',', '%2C')
            print(f"::notice file={safe_path}::Direct dependent of changed code")


def main(argv: list[str] | None = None) -> int:
    args = make_parser().parse_args(argv)
    try:
        if args.base and not args.git_diff:
            raise ValueError("--base requires --git-diff")
        root, positional, implicit_diff = _targets_and_root(args.targets)
        files = scan_repository(root, max_files=args.max_files)
        resolved_root = root.resolve()
        explicit = resolve_changed_paths(args.changed + positional, resolved_root, files)
        use_git = args.git_diff or implicit_diff
        git_paths = collect_changed_paths(resolved_root, args.base) if use_git else []
        changed = sorted(set(explicit) | set(git_paths))
        stack = detect_stack(resolved_root, files)
        edges = build_dependency_edges(resolved_root, files)
        impact = analyze_change_impact(changed, edges, {item["path"] for item in files}) if (explicit or use_git) else None
        if impact is not None:
            impact["risk"] = assess_impact(impact)
        report = build_report(resolved_root, files, stack, edges, impact=impact)
        if args.output:
            json_path, md_path = write_reports(report, Path(args.output))
        if args.graph_dot:
            dot_path = write_dot(files, edges, Path(args.graph_dot))
        html_path = None
        if args.html or args.view:
            html_path = write_html(report, Path(args.html or "impactweft-impact.html"))
        if args.view and html_path:
            webbrowser.open(html_path.resolve().as_uri())
        if args.format == "github-pr":
            _github_summary(report)
        else:
            print(render_summary(report, color=sys.stdout.isatty() and 'NO_COLOR' not in os.environ))
        if args.output:
            print(f"Reports: {json_path} and {md_path}")
        if args.graph_dot:
            print(f"Dependency graph: {dot_path}")
        if html_path:
            print(f"HTML impact report: {html_path}")
    except (OSError, ValueError) as exc:
        print(f"ImpactWeft error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
