"""Reproducible synthetic benchmarks for the Python scan and impact pipeline.

Use --fan-in 1 for a linear chain or a larger value for a denser dependency DAG.
Run from the repository root: python benchmarks/benchmark_scan.py --files 1000 --fan-in 20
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


def benchmark(file_count: int, fan_in: int = 1) -> dict:
    with tempfile.TemporaryDirectory(prefix="impactweft-bench-") as temporary:
        root = Path(temporary) / "repo"
        root.mkdir()
        for index in range(file_count):
            dependencies = [
                f"import module_{target:05d}\n"
                for target in range(index + 1, min(file_count, index + fan_in + 1))
            ]
            (root / f"module_{index:05d}.py").write_text(
                "".join(dependencies) + "VALUE = 1\n", encoding="utf-8"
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
            "benchmark": "synthetic-python-import-dag",
            "fan_in": fan_in,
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


def benchmark_path(path: str) -> dict:
    root = Path(path).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(str(root))

    started = time.perf_counter()
    files = scan_repository(root)
    scan_seconds = time.perf_counter() - started
    started = time.perf_counter()
    edges = build_dependency_edges(root, files)
    graph_seconds = time.perf_counter() - started

    resolved_targets = sorted({
        edge["target"] for edge in edges
        if edge.get("resolved") and edge.get("target")
    })
    changed = resolved_targets[0] if resolved_targets else (
        files[0]["path"] if files else None
    )
    started = time.perf_counter()
    impact = analyze_change_impact(
        [changed] if changed else [], edges, {item["path"] for item in files}
    )
    impact_seconds = time.perf_counter() - started

    return {
        "benchmark": "repository-snapshot",
        "repository": str(root),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "scanned_files": len(files),
        "dependency_edges": len(edges),
        "resolved_edges": sum(edge["resolved"] for edge in edges),
        "changed_path": changed,
        "affected_files": impact["affected_files"],
        "scan_seconds": round(scan_seconds, 6),
        "dependency_graph_seconds": round(graph_seconds, 6),
        "impact_seconds": round(impact_seconds, 6),
        "total_seconds": round(scan_seconds + graph_seconds + impact_seconds, 6),
        "note": "Repository snapshot; timings depend on hardware and repository contents.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--files", type=int, default=1000)
    parser.add_argument("--fan-in", type=int, default=1, help="Maximum outgoing imports per file (1 = linear chain)")
    parser.add_argument("--path", help="Benchmark an existing repository without executing its code")
    args = parser.parse_args()
    if args.path:
        if args.fan_in != 1:
            parser.error("--fan-in applies only to synthetic benchmarks")
        result = benchmark_path(args.path)
    else:
        if args.files < 2 or args.files > 20_000:
            parser.error("--files must be between 2 and 20000")
        if args.fan_in < 1 or args.fan_in > min(100, args.files - 1):
            parser.error("--fan-in must be between 1 and min(100, files - 1)")
        result = benchmark(args.files, args.fan_in)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
