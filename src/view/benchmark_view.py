"""Formatting of benchmark comparison results."""


class BenchmarkView:
    @staticmethod
    def display(results):
        print(f"{'Size':>6}  {'Implementation':<12} {'Average (s)':>14}  "
              f"{'Speedup':>9}  Correct")
        for result in results:
            print(f"{result.size:>3}x{result.size:<2}  "
                  f"{result.implementation:<12} {result.average_seconds:>14.6f}  "
                  f"{result.speedup_vs_python:>8.2f}x  {result.correct}")
