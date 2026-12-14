"""Markdown and JSON report serialization."""
import json
from pathlib import Path


REASON_LABELS = {
    "resolved_relative": "resolved relative path",
    "resolved_tsconfig_alias": "resolved tsconfig/jsconfig alias",
    "resolved_base_url": "resolved through baseUrl",
    "local_target_not_found": "relative target is absent from scanned files",
    "alias_target_not_found": "configured alias matched, but its target was not found",
    "declared_package_dependency": "declared in a scanned package.json; external package",
    "node_builtin": "Node.js built-in module",
    "unclassified_bare_specifier": "not matched to a local alias or declared package",
    "base_url_outside_repository": "configured baseUrl points outside the repository",
    "empty_specifier": "empty import specifier",
}


def _edge_kind(edge: dict) -> str:
    return edge.get("kind") or ("local" if edge.get("resolved") else "unresolved")


def build_report(
    root: Path, files: list[dict], stack: list[str], edges: list[dict],
    impact: dict | None = None
) -> dict:
    languages = {}
    for item in files:
        if item["language"] != "Other":
            languages[item["language"]] = languages.get(item["language"], 0) + 1
    resolver_counts = {}
    classifications = {}
    for edge in edges:
        resolver = edge.get("resolver", "unknown")
        resolver_counts.setdefault(resolver, {"references": 0, "resolved": 0})
        resolver_counts[resolver]["references"] += 1
        resolver_counts[resolver]["resolved"] += int(edge["resolved"])
        kind = _edge_kind(edge)
        classifications[kind] = classifications.get(kind, 0) + 1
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
            "classifications": dict(sorted(classifications.items())),
            "resolvers": resolver_counts,
            "edges": edges
        },
        "change_impact": impact,
        "limitations": [
            "Python resolution uses static AST imports and scanned package/module paths only.",
            "Namespace packages, runtime path mutation, dynamic imports and plugin loading may be missed.",
            "JavaScript/TypeScript imports use token scanning and conservative tsconfig/jsconfig path resolution; computed imports, inherited config chains, package exports maps, and bundler-specific rules may be missed.",
            "Declared package dependencies are classified as external; package installation and runtime availability are not verified.",
            "Security findings are not produced by this tool."
        ]
    }


def _describe_edge(edge: dict) -> str:
    kind = _edge_kind(edge)
    reason = edge.get("resolution_reason")
    if edge.get("resolved"):
        return f" (local: {edge['target']})"
    if kind == "external":
        return " (external package)"
    if kind == "builtin":
        return " (Node.js built-in)"
    if reason:
        return f" (unresolved: {REASON_LABELS.get(reason, reason)})"
    return " (unresolved; reason not classified)"


def to_markdown(report: dict) -> str:
    summary = report["summary"]
    langs = summary["languages"] or {"No recognized source files": 0}
    stack = report["detected_stack"] or ["No known stack markers detected"]
    dependencies = report["dependencies"]
    lines = [
        f"# ImpactWeft report: {report['repository']}", "",
        "## Executive summary", "",
        f"- Files scanned: **{summary['files_scanned']}**",
        f"- Total scanned size: **{summary['total_size_bytes']} bytes**",
        f"- Dependency references: **{dependencies['references_found']}**",
        f"- Resolved local edges: **{dependencies['local_edges_resolved']}**",
        "", "## Detected stack", ""
    ]
    lines.extend(f"- {item}" for item in stack)
    lines += ["", "## Languages", ""]
    lines.extend(f"- {name}: {count} file(s)" for name, count in langs.items())
    lines += ["", "## Dependency resolution", ""]
    for resolver, counts in sorted(dependencies["resolvers"].items()):
        lines.append(f"- {resolver}: {counts['resolved']}/{counts['references']} local references resolved")
    if dependencies.get("classifications"):
        lines += ["", "## Dependency classification", ""]
        lines.extend(
            f"- {kind}: {count}"
            for kind, count in dependencies["classifications"].items()
        )
    lines += ["", "## Dependency references", ""]
    if dependencies["edges"]:
        lines.extend(
            f"- {edge['source']}:{edge['line']} -> {edge['reference']}{_describe_edge(edge)}"
            for edge in dependencies["edges"]
        )
    else:
        lines.append("No supported import references found.")

    impact = report.get("change_impact")
    if impact is not None:
        changed = ", ".join(impact["changed_files"])
        direct = ", ".join(impact["direct_dependents"]) or "None detected"
        transitive = ", ".join(impact["transitive_dependents"]) or "None detected"
        lines += [
            "", "## Change impact", "",
            f"- Changed files: {changed}",
            f"- Changed files not scanned: {impact['changed_files_not_scanned'] or 'None'}",
            f"- Direct dependents: {direct}",
            f"- Transitive dependents: {transitive}",
            f"- Affected files: **{impact['affected_files']}**",
            f"- Evidence scope: {impact['confidence']}",
            "", "### Evidence paths", ""
        ]
        if impact["impact_evidence"]:
            for proof in impact["impact_evidence"]:
                steps = [proof["chain"][0]["target"]]
                for edge in proof["chain"]:
                    location = f":{edge['line']}" if edge["line"] else ""
                    steps.append(
                        f"{edge['source']}{location} imports it via {edge['reference']}"
                    )
                lines.append(f"- **{proof['file']}**: " + " <- ".join(steps))
        else:
            lines.append("No resolved dependency path was found.")
        lines += ["", "### Impact limitations", ""]
        lines.extend(f"- {item}" for item in impact["limitations"])

    lines += ["", "## Limitations", ""]
    lines.extend(f"- {item}" for item in report["limitations"])
    return "\n".join(lines) + "\n"


def write_reports(report: dict, output: Path) -> tuple[Path, Path]:
    output.mkdir(parents=True, exist_ok=True)
    json_path = output / "impactweft-report.json"
    md_path = output / "impactweft-report.md"
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path.write_text(to_markdown(report), encoding="utf-8")
    return json_path, md_path
