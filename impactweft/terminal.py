"""Color-aware, dependency-free terminal impact tree."""
import sys


def _location(edge: dict) -> str:
    line = edge.get("line")
    return f"{edge['source']}:{line}" if line else edge["source"]


def render_summary(report: dict, max_rows: int = 40, color: bool = False) -> str:
    """Render scan and change-impact results as a readable depth tree."""
    def paint(value: str, code: str) -> str:
        return f"\033[{code}m{value}\033[0m" if color else value

    summary = report["summary"]
    languages = ", ".join(sorted(summary["languages"])) or "no recognized languages"
    lines = [
        paint(f"ImpactWeft · {report['repository']}", "1;36"),
        f"Scanned {summary['files_scanned']} files · {languages}",
    ]
    impact = report.get("change_impact")
    if impact is None:
        lines.extend(["", "No change set supplied. Use --git-diff or pass file paths."])
        return "\n".join(lines)

    changed = impact["changed_files"]
    lines.extend(["", paint("Change impact", "1;37"),
                  f"Changed: {', '.join(changed) if changed else 'none detected'}",
                  f"Affected files: {impact['affected_files']}"])
    risk = impact.get("risk")
    if risk:
        level = risk["level"]
        code = {"LOW": "32", "MEDIUM": "33", "HIGH": "31"}[level]
        lines.append(f"Risk: {paint(level, '1;' + code)} "
                     f"({risk['production_count']} production, {risk['test_count']} test files affected)")
    if not impact["impact_evidence"]:
        lines.extend(["", "No resolved dependent files found."])
    else:
        rows = sorted(impact["impact_evidence"], key=lambda proof: (proof["depth"], proof["file"]))
        for depth in sorted({item["depth"] for item in rows}):
            group = [item for item in rows if item["depth"] == depth]
            label = "Direct" if depth == 1 else "Transitive"
            lines.extend(["", paint(f"{label} · DEPTH {depth} ({len(group)} files)", "1;33" if depth == 1 else "1;36")])
            shown = group[:max_rows]
            for index, proof in enumerate(shown):
                prefix = "└── " if index == len(shown) - 1 else "├── "
                evidence = " -> ".join(_location(edge) for edge in proof["chain"])
                lines.append(prefix + proof["file"] + "  ← " + evidence)
            if len(group) > len(shown):
                lines.append(f"… and {len(group) - len(shown)} more")
    if risk:
        lines.extend(["", "Suggested tests: " + risk["suggested_test_command"]])
    return "\n".join(lines)
