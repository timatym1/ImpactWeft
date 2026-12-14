"""Reproducible synthetic benchmark for the Python scan and impact pipeline.

This measures a generated import chain, not a representative production repository.
Run from the repository root: python benchmarks/benchmark_scan.py --files 1000
"""
import argparse
import json
import platform
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from impactweft.impact import analyze_change_impact
from impactweft.imports import build_dependency_edges
from impactweft.scanner import scan_repository


def benchmark(file_count: int) -> dict:
    with tempfile.TemporaryDirectory(prefix="impactweft-bench-") as temporary:
        root = Path(temporary) / "repo"
        root.mkdir()
        for index in range(file_count):
            dependency = f"import module_{index + 1:05d}\n" if index + 1 < file_count else ""
            (root / f"module_{index:05d}.py").write_text(
                dependency + "VALUE = 1\n", encoding="utf-8"
            )

        started = time.perf_counter()
        files = scan_repository(root)
        scan_seconds = time.perf_counter() - started

        started = time.perf_counter()
        edges = build_dependency_edges(root, files)
        graph_seconds = time.perf_counter() - started

        started = time.perf_counter()
        impact = analyze_change_impact(
            [f"module_{file_count - 1:05d}.py"],
            edges,
            {item["path"] for item in files},
        )
        impact_seconds = time.perf_counter() - started

        return {
            "benchmark": "synthetic-python-import-chain",
            "python": platform.python_version(),
            "platform": platform.platform(),
            "requested_files": file_count,
            "scanned_files": len(files),
            "dependency_edges": len(edges),
            "resolved_edges": sum(edge["resolved"] for edge in edges),
            "affected_files": impact["affected_files"],
            "scan_seconds": round(scan_seconds, 6),
            "dependency_graph_seconds": round(graph_seconds, 6),
            "impact_seconds": round(impact_seconds, 6),
            "total_seconds": round(scan_seconds + graph_seconds + impact_seconds, 6),
            "note": "Synthetic microbenchmark; timings depend on runner and are not production claims.",
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--files", type=int, default=1000)
    args = parser.parse_args()
    if args.files < 2 or args.files > 20_000:
        parser.error("--files must be between 2 and 20000")
    print(json.dumps(benchmark(args.files), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
