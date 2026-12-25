# AI Matrix Multiplication Accelerator

An educational Linux x86-64 project comparing a pure-Python correctness
reference, a conventional C implementation, and a System V AMD64 Assembly
implementation of row-major double-precision matrix multiplication. The MVC
console application keeps models and operations separate from controllers and
views. The native Assembly source uses GNU assembler syntax and SSE2 scalar
floating-point instructions; no NASM, SIMD-width assumptions, or third-party
Python packages are required.

# Supporting Write up
https://dev.to/jds64/from-dot-products-to-artificial-intelligence-exploring-the-mathematical-foundations-of-ai-through-5282

## Requirements

- Linux x86-64 and the System V AMD64 ABI
- Python 3.9 or newer
- GCC and GNU binutils (`as`)

The project has no extra Python dependencies. The Assembly routine uses
baseline x86-64 SSE2, which is available on x86-64 processors.

## macOS development with Docker

This project targets Linux x86-64 and does not currently build natively on macOS. macOS uses the Mach-O object format and a different platform ABI, while this project uses Linux ELF objects and the System V AMD64 ABI.

You can still use macOS Terminal to develop and run the project inside an Ubuntu Docker container.

### Setup

1. Install and start [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop/).
2. Open Terminal and navigate to the repository's root directory.
3. Start an Ubuntu container:

```bash
docker run --rm -it --platform linux/amd64 \
  -v "$PWD":/workspace \
  -w /workspace \
  ubuntu:24.04 bash
```

4. Inside the container, install the required tools:

```bash
apt update
apt install -y build-essential python3
```

5. Build and run the project:

```bash
make clean
make
make test
make run
```

### Notes

- The `--platform linux/amd64` option ensures the container uses the project's target architecture. This is particularly important on Apple silicon Macs (M-series).
- Docker Desktop may use emulation to run x86-64 containers on Apple silicon.
- The repository is mounted at `/workspace`, so source changes and generated build files remain on your Mac.
- The container is removed when you exit. Packages installed inside it are not retained, so they must be installed again when starting a fresh container.

## Build and run

```sh
make                 # build build/libmatrix.so from C and Assembly sources
make run             # launch the interactive MVC console application
```

Choose the demonstration multiplication and then `python`, `c`, or `assembly`.
The Python implementation can also be used directly:

```sh
python3 -c 'from python.matrix_multiply import matrix_multiply; print(matrix_multiply([[1, 2]], [[3], [4]]))'
```

The native routines are exposed through `ctypes`; the shared library is built
before timing, so compile time is excluded from all measurements.

## Tests and benchmarks

```sh
make test
make benchmark
python3 -m benchmarks.benchmark_runner --sizes 2 16 --repeats 5 --output /tmp/matrix.csv
```

The test target builds the native library and runs `unittest`, including
independent C/Assembly comparisons against Python. Benchmarks use deterministic
random inputs, repeated timings, check numerical agreement, and write dynamic
per-size/per-implementation averages and speedups to `benchmarks/results.csv`.
Times depend on the machine and are not committed as claims about which
implementation is faster.

## Architecture

- `src/model`: validated `Matrix`, `MatrixValidator`, operations, and benchmark
  result data.
- `src/view`: console, matrix, and benchmark presentation.
- `src/controller`: application flow, matrix dispatch, and benchmark orchestration.
- `python`, `c`, `assembly`: standalone reference and native implementation sources.
- `benchmarks`: repeatable runner and generated CSV results.
- `tests`: focused `unittest` cases.

## Native interface and limitations

The C header `c/matrix_multiply.h` documents both native functions. Each takes
three caller-owned row-major `double` buffers followed by `rows_a`, `cols_a`,
and `cols_b`, and returns `0` on success, `-1` for a required null pointer, or
`-2` if a dimension product would overflow. The Assembly implementation follows
the System V AMD64 argument convention (`rdi`, `rsi`, `rdx`, `rcx`, `r8`, `r9`),
uses `xmm0` for the dot-product accumulator and `xmm1`/`xmm2` for operands, and
preserves the callee-saved registers it uses. Matrix buffers are assumed to
contain the number of elements implied by their dimensions; raw C callers are
responsible for allocating buffers of that size. The native binding currently
targets Linux x86-64, not Windows or macOS ABIs. Assembly uses scalar SSE2
operations for portability and clarity rather than a vectorized AVX kernel.
