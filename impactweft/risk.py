"""Heuristic blast-radius summary; this is not a security or defect detector."""
import shlex
from pathlib import Path


def is_test_file(path: str) -> bool:
    parts = {part.lower() for part in Path(path).parts}
    name = Path(path).name.lower()
    return (
        bool(parts & {"test", "tests", "__tests__", "spec", "specs"})
        or name.startswith(("test_", "spec_"))
        or name.endswith(("_test.py", ".spec.ts", ".spec.tsx", ".test.ts", ".test.tsx"))
    )


def assess_impact(impact: dict) -> dict:
    """Separate test and production dependents and assign a documented heuristic tier."""
    evidence = impact.get("impact_evidence", [])
    tests = sorted(item["file"] for item in evidence if is_test_file(item["file"]))
    production = sorted(item["file"] for item in evidence if not is_test_file(item["file"]))
    count = len(production)
    level = "LOW" if count <= 2 else "MEDIUM" if count <= 7 else "HIGH"
    suggested = tests[:12]
    if not suggested:
        suggested = [path for path in impact.get("changed_files", []) if is_test_file(path)][:12]
    command = (
        "pytest " + " ".join(shlex.quote(path) for path in suggested)
        if suggested else "Run the test suite configured by your project"
    )
    return {
        "level": level,
        "production_files": production,
        "production_count": len(production),
        "test_files": tests,
        "test_count": len(tests),
        "suggested_tests": suggested,
        "suggested_test_command": command,
        "method": "Heuristic based on production dependents: LOW 0–2, MEDIUM 3–7, HIGH 8+; not a defect probability.",
    }
