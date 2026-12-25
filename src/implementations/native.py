"""ctypes bindings to the C and System V AMD64 implementations."""

import ctypes
from functools import lru_cache
from pathlib import Path


_LIBRARY = Path(__file__).resolve().parents[2] / "build" / "libmatrix.so"


@lru_cache(maxsize=1)
def _load_library():
    if not _LIBRARY.is_file():
        raise RuntimeError(
            f"native library not found at {_LIBRARY}; run `make` before choosing C or Assembly"
        )
    try:
        library = ctypes.CDLL(str(_LIBRARY))
    except OSError as error:
        raise RuntimeError(f"could not load native library {_LIBRARY}: {error}") from error

    signature = [
        ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double),
        ctypes.c_size_t,
        ctypes.c_size_t,
        ctypes.c_size_t,
    ]
    for name in ("matrix_multiply_c", "matrix_multiply_asm"):
        function = getattr(library, name)
        function.argtypes = signature
        function.restype = ctypes.c_int
    return library


def multiply_native(implementation, left, right):
    if implementation not in ("c", "assembly"):
        raise ValueError(f"not a native implementation: {implementation}")
    library = _load_library()
    symbol = "matrix_multiply_asm" if implementation == "assembly" else "matrix_multiply_c"
    function = getattr(library, symbol)
    left_data = left.flattened()
    right_data = right.flattened()
    left_values = (ctypes.c_double * len(left_data))(*left_data)
    right_values = (ctypes.c_double * len(right_data))(*right_data)
    output_count = left.rows * right.cols
    output = (ctypes.c_double * output_count)()
    status = function(
        left_values, right_values, output,
        left.rows, left.cols, right.cols,
    )
    if status == -1:
        raise RuntimeError("native implementation rejected a null matrix pointer")
    if status == -2:
        raise OverflowError("native implementation detected a matrix size overflow")
    if status != 0:
        raise RuntimeError(f"native implementation failed with status {status}")
    return [
        list(output[row * right.cols:(row + 1) * right.cols])
        for row in range(left.rows)
    ]
