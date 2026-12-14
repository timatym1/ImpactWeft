"""Concise, dependency-free terminal summary rendering."""


def _location(edge: dict) -> str:
    line = edge.get("line")
    return f"{edge['source']}:{line}" if line else edge["source"]


def render_summary(report: dict, max_rows: int = 20) -> str:
    """Render scan and change-impact results without writing report files."""
    summary = report["summary"]
    languages = ", ".join(sorted(summary["languages"])) or "no recognized languages"
    lines = [
        f"ImpactWeft · {report['repository']}",
        f"Scanned {summary['files_scanned']} files · {languages}",
    ]
    impact = report.get("change_impact")
    if impact is None:
        lines.extend([
            "",
            "No change set supplied. Use --git-diff or --changed to inspect impact.",
        ])
        return "\n".join(lines)

    changed = impact["changed_files"]
    lines.extend(["", "Change impact", f"Changed: {', '.join(changed) if changed else 'none detected'}"])
    lines.append(f"Affected files: {impact['affected_files']}")
    if not impact["impact_evidence"]:
        lines.extend(["", "No resolved dependent files found."])
        return "\n".join(lines)

    rows = sorted(
        impact["impact_evidence"],
        key=lambda proof: (proof["depth"], proof["file"]),
    )
    file_width = min(max(len("DEPENDENT FILE"), *(len(row["file"]) for row in rows)), 52)
    evidence_rows = []
    for proof in rows[:max_rows]:
        evidence = " -> ".join(_location(edge) for edge in proof["chain"])
        evidence_rows.append((str(proof["depth"]), proof["file"], evidence))
    lines.extend([
        "",
        f"{'DEPTH':<5}  {'DEPENDENT FILE':<{file_width}}  IMPORT EVIDENCE",
        f"{'-' * 5}  {'-' * file_width}  {'-' * 24}",
    ])
    for depth, path, evidence in evidence_rows:
        lines.append(f"{depth:<5}  {path:<{file_width}}  {evidence}")
    remaining = len(rows) - len(evidence_rows)
    if remaining:
        lines.append(f"... and {remaining} more affected file(s)")
    return "\n".join(lines)
