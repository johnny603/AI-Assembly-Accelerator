"""A single measured implementation result."""

from dataclasses import dataclass


@dataclass(frozen=True)
class BenchmarkResult:
    size: int
    implementation: str
    average_seconds: float
    speedup_vs_python: float
    correct: bool
