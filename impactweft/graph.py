"""Dependency graph export helpers."""
import json
from pathlib import Path


def to_dot(files: list[dict], edges: list[dict]) -> str:
    lines = [
        "digraph dependencies {",
        "  rankdir=LR;",
        '  graph [label="ImpactWeft dependency graph", labelloc="t"];',
        '  node [shape=box, style="rounded"];',
    ]
    for item in sorted(files, key=lambda value: value["path"]):
        path = item["path"]
        lines.append(f"  {json.dumps(path)} [label={json.dumps(path)}];")
    for edge in sorted(edges, key=lambda value: (
        value.get("source", ""), value.get("target") or "", value.get("reference", "")
    )):
        if not edge.get("resolved") or not edge.get("target"):
            continue
        label = edge.get("reference", "import")
        if edge.get("line"):
            label = f"{label} @ {edge['line']}"
        lines.append(
            f"  {json.dumps(edge['source'])} -> {json.dumps(edge['target'])} "
            f"[label={json.dumps(label)}];"
        )
    lines.append("}")
    return "\n".join(lines) + "\n"


def write_dot(files: list[dict], edges: list[dict], output: Path) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(to_dot(files, edges), encoding="utf-8")
    return output
