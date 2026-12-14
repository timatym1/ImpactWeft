"""Deterministic reverse-dependency analysis with traceable import evidence."""
from collections import deque


def analyze_change_impact(
    changed_paths: list[str], edges: list[dict], known_paths: set[str] | None = None
) -> dict:
    changed = sorted({path.removeprefix("./") for path in changed_paths if path})
    reverse: dict[str, list[dict]] = {}
    for edge in edges:
        target = edge.get("target")
        if edge.get("resolved") and target and edge.get("source"):
            reverse.setdefault(target, []).append(edge)
    for dependents in reverse.values():
        dependents.sort(key=lambda edge: (
            edge["source"], edge.get("line", 0), edge.get("reference", "")
        ))

    distances: dict[str, int] = {}
    evidence_paths: dict[str, list[dict]] = {}
    frontier = deque(changed)
    visited = set(changed)
    while frontier:
        current = frontier.popleft()
        distance = distances.get(current, 0) + 1
        for edge in reverse.get(current, []):
            dependent = edge["source"]
            if dependent in visited:
                continue
            visited.add(dependent)
            distances[dependent] = distance
            evidence_paths[dependent] = evidence_paths.get(current, []) + [edge]
            frontier.append(dependent)

    direct = sorted(path for path, depth in distances.items() if depth == 1)
    transitive = sorted(path for path, depth in distances.items() if depth > 1)
    proof = []
    for path in sorted(evidence_paths):
        chain = [{
            "source": edge["source"],
            "target": edge["target"],
            "reference": edge["reference"],
            "line": edge.get("line"),
            "resolver": edge.get("resolver", "unknown"),
        } for edge in evidence_paths[path]]
        proof.append({"file": path, "depth": distances[path], "chain": chain})
    missing = sorted(set(changed) - known_paths) if known_paths is not None else []
    return {
        "changed_files": changed,
        "changed_files_not_scanned": missing,
        "direct_dependents": direct,
        "transitive_dependents": transitive,
        "impact_evidence": proof,
        "affected_files": len(distances),
        "confidence": "static-import-evidence",
        "limitations": [
            "Only resolved static import edges are traversed.",
            "Deleted or unscanned changed files may have no resolvable incoming edges.",
            "Dynamic imports, runtime calls, reflection, namespace packages, and non-literal dynamic imports, bundler-only aliases, and package export maps are not included.",
            "Affected files are candidates for review, not proof of a defect."
        ],
    }
