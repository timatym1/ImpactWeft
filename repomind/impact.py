"""Deterministic reverse-dependency analysis for changed files."""
from collections import deque


def analyze_change_impact(changed_paths: list[str], edges: list[dict]) -> dict:
    changed = sorted({path.removeprefix("./") for path in changed_paths if path})
    reverse: dict[str, set[str]] = {}
    for edge in edges:
        target = edge.get("target")
        source = edge.get("source")
        if edge.get("resolved") and target and source:
            reverse.setdefault(target, set()).add(source)

    distances: dict[str, int] = {}
    frontier = deque(changed)
    visited = set(changed)
    while frontier:
        current = frontier.popleft()
        distance = distances.get(current, 0) + 1
        for dependent in sorted(reverse.get(current, set())):
            if dependent in visited:
                continue
            visited.add(dependent)
            distances[dependent] = distance
            frontier.append(dependent)

    direct = sorted(path for path, depth in distances.items() if depth == 1)
    transitive = sorted(path for path, depth in distances.items() if depth > 1)
    return {
        "changed_files": changed,
        "direct_dependents": direct,
        "transitive_dependents": transitive,
        "affected_files": len(distances),
        "confidence": "static-import-graph-only",
        "limitations": [
            "Only resolved static import edges are traversed.",
            "Dynamic imports, runtime calls, reflection, and unresolved aliases are not included.",
            "Affected files are candidates for review, not proof of a defect."
        ],
    }
