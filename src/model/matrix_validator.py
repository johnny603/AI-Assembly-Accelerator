"""Validation shared by matrix models and controllers."""

import math
import numbers


class MatrixValidator:
    @staticmethod
    def validate_data(rows, columns, values):
        if isinstance(rows, bool) or not isinstance(rows, int) or rows < 0:
            raise ValueError("matrix rows must be a non-negative integer")
        if isinstance(columns, bool) or not isinstance(columns, int) or columns < 0:
            raise ValueError("matrix columns must be a non-negative integer")
        if len(values) != rows:
            raise ValueError(f"expected {rows} rows, got {len(values)}")
        for row in values:
            if len(row) != columns:
                raise ValueError(f"expected {columns} columns in every row")
            for value in row:
                if isinstance(value, bool) or not isinstance(value, numbers.Real):
                    raise ValueError("matrix values must be real numbers")
                if not math.isfinite(value):
                    raise ValueError("matrix values must be finite")

    @staticmethod
    def validate_multiplication(left, right):
        if left.cols != right.rows:
            raise ValueError(
                f"cannot multiply {left.rows}x{left.cols} by "
                f"{right.rows}x{right.cols} matrices"
            )
