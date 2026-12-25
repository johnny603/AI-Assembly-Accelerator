"""Dispatch matrix operations to the available implementations."""

from python.matrix_multiply import matrix_multiply as python_multiply

from .matrix import Matrix
from .matrix_validator import MatrixValidator


class MatrixOperations:
    IMPLEMENTATIONS = ("python", "c", "assembly")

    @staticmethod
    def multiply(left, right, implementation="python"):
        MatrixValidator.validate_multiplication(left, right)
        if implementation not in MatrixOperations.IMPLEMENTATIONS:
            raise ValueError(f"unknown implementation: {implementation}")

        if left.rows == 0:
            return Matrix(0, right.cols, ())
        if left.cols == 0:
            return Matrix(
                left.rows, right.cols,
                tuple(tuple(0.0 for _ in range(right.cols)) for _ in range(left.rows)),
            )

        if implementation == "python":
            result = python_multiply(left.to_nested(), right.to_nested())
            return Matrix.from_nested(result, columns=right.cols)

        from src.implementations.native import multiply_native

        return Matrix(
            left.rows,
            right.cols,
            multiply_native(implementation, left, right),
        )
