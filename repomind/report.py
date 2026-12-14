"""Markdown and JSON report serialization."""
import json
from pathlib import Path


def build_report(
    root: Path, files: list[dict], stack: list[str], edges: list[dict],
    impact: dict | None = None
) -> dict:
    languages = {}
    for item in files:
        if item["language"] != "Other":
            languages[item["language"]] = languages.get(item["language"], 0) + 1
    return {
        "repository": root.name,
        "root": str(root),
        "summary": {
            "files_scanned": len(files),
            "total_size_bytes": sum(item["size_bytes"] for item in files),
            "languages": dict(sorted(languages.items()))
        },
        "detected_stack": stack,
        "files": files,
        "dependencies": {
            "references_found": len(edges),
            "local_edges_resolved": sum(edge["resolved"] for edge in edges),
            "edges": edges
        },
        "change_impact": impact,
        "limitations": [
            "Import extraction is heuristic and does not execute project code.",
            "Python module references are listed but not resolved to local files.",
            "Dynamic imports, aliases, generated files and framework-specific resolution may be missed.",
            "Security findings are not produced by this MVP."
        ]
    }


def to_markdown(report: dict) -> str:
    summary = report["summary"]
    langs = summary["languages"] or {"No recognized source files": 0}
    stack = report["detected_stack"] or ["No known stack markers detected"]
    lines = [
        f"# RepoMind report: {report['repository']}", "",
        "## Executive summary", "",
        f"- Files scanned: **{summary['files_scanned']}**",
        f"- Total scanned size: **{summary['total_size_bytes']} bytes**",
        f"- Dependency references: **{report['dependencies']['references_found']}**",
        f"- Resolved local edges: **{report['dependencies']['local_edges_resolved']}**",
        "", "## Detected stack", ""
    ]
    lines.extend(f"- {item}" for item in stack)
    lines += ["", "## Languages", ""]
    lines.extend(f"- {name}: {count} file(s)" for name, count in langs.items())
    lines += ["", "## Dependency references", ""]
    if report["dependencies"]["edges"]:
        lines.extend(
            f"- `{edge['source']}` -> `{edge['reference']}`"
            + (f" (resolved: `{edge['target']}`)" if edge["resolved"] else " (unresolved)")
            for edge in report["dependencies"]["edges"]
        )
    else:
        lines.append("No supported import references found.")

    impact = report.get("change_impact")
    if impact is not None:
        changed = ", ".join("`" + path + "`" for path in impact["changed_files"])
        direct = ", ".join("`" + path + "`" for path in impact["direct_dependents"]) or "None detected"
        transitive = ", ".join("`" + path + "`" for path in impact["transitive_dependents"]) or "None detected"
        lines += [
            "", "## Change impact", "",
            f"- Changed files: {changed}",
            f"- Direct dependents: {direct}",
            f"- Transitive dependents: {transitive}",
            f"- Affected files: **{impact['affected_files']}**",
            f"- Evidence scope: `{impact['confidence']}`",
            "", "### Impact limitations", ""
        ]
        lines.extend(f"- {item}" for item in impact["limitations"])

    lines += ["", "## Limitations", ""]
    lines.extend(f"- {item}" for item in report["limitations"])
    return "\n".join(lines) + "\n"


def write_reports(report: dict, output: Path) -> tuple[Path, Path]:
    output.mkdir(parents=True, exist_ok=True)
    json_path = output / "repomind-report.json"
    md_path = output / "repomind-report.md"
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path.write_text(to_markdown(report), encoding="utf-8")
    return json_path, md_path
