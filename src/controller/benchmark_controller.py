"""Coordinates benchmark execution and presentation."""

from benchmarks.benchmark_runner import run_benchmarks
from src.view.benchmark_view import BenchmarkView


class BenchmarkController:
    def run(self, sizes=(2, 16, 64, 128, 256), repeats=3, output=None):
        results = run_benchmarks(sizes=sizes, repeats=repeats, output=output)
        BenchmarkView.display(results)
        return results
