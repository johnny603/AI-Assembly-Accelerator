# Benchmarking

Run `make benchmark` to measure sizes 2, 16, 64, 128, and 256 with three
repetitions per implementation. `python3 -m benchmarks.benchmark_runner --sizes
64 128 --repeats 5 --output /tmp/results.csv` selects a smaller run.

Input generation and native-library compilation happen outside timed calls.
Each reported average is the arithmetic mean of repeated `perf_counter`
measurements, including the Python-to-C `ctypes` call overhead. The benchmark
checks each result against Python using a relative tolerance, reports speedup
relative to Python, and writes current results to CSV; no timing results are
hardcoded.
