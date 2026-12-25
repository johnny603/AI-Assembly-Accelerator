"""Dynamically measure Python, C, and Assembly matrix multiplication."""

import argparse
import csv
import random
import time
from pathlib import Path

from src.model.matrix import Matrix
from src.model.matrix_operations import MatrixOperations


DEFAULT_SIZES = (2, 16, 64, 128, 256)
DEFAULT_OUTPUT = Path(__file__).resolve().parent / "results.csv"


def _make_inputs(size):
    generator = random.Random(size)
    left = Matrix.from_nested(
        [[generator.uniform(-1.0, 1.0) for _ in range(size)] for _ in range(size)]
    )
    right = Matrix.from_nested(
        [[generator.uniform(-1.0, 1.0) for _ in range(size)] for _ in range(size)]
    )
    return left, right


def run_benchmarks(sizes=DEFAULT_SIZES, repeats=3, output=DEFAULT_OUTPUT):
    if repeats < 1:
        raise ValueError("repeats must be at least 1")
    if any(size < 1 for size in sizes):
        raise ValueError("benchmark sizes must be positive")

    from src.model.benchmark_result import BenchmarkResult

    all_results = []
    for size in sizes:
        left, right = _make_inputs(size)
        reference = MatrixOperations.multiply(left, right, "python")
        for implementation in ("c", "assembly"):
            MatrixOperations.multiply(left, right, implementation)
        python_average = None
        pending_results = []
        for implementation in MatrixOperations.IMPLEMENTATIONS:
            durations = []
            correct = True
            for _ in range(repeats):
                start = time.perf_counter()
                result = MatrixOperations.multiply(left, right, implementation)
                durations.append(time.perf_counter() - start)
                correct = correct and _approximately_equal(reference, result)
            average = sum(durations) / repeats
            if implementation == "python":
                python_average = average
            pending_results.append((implementation, average, correct))

        all_results.extend(
            BenchmarkResult(
                size, implementation, average,
                python_average / average if average else 0.0, correct,
            )
            for implementation, average, correct in pending_results
        )

    if output is not None:
        output = Path(output)
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file, lineterminator="\n")
            writer.writerow(
                ("size", "implementation", "average_seconds",
                 "speedup_vs_python", "correct")
            )
            writer.writerows(
                (r.size, r.implementation, f"{r.average_seconds:.9f}",
                 f"{r.speedup_vs_python:.6f}", r.correct)
                for r in all_results
            )
    return all_results


def _approximately_equal(left, right):
    return all(
        abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))
        for left_row, right_row in zip(left.values, right.values)
        for a, b in zip(left_row, right_row)
    ) and left.rows == right.rows and left.cols == right.cols


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", nargs="+", type=int, default=DEFAULT_SIZES)
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    results = run_benchmarks(args.sizes, args.repeats, args.output)
    from src.view.benchmark_view import BenchmarkView

    BenchmarkView.display(results)
    print(f"CSV written to {args.output}")


if __name__ == "__main__":
    main()
