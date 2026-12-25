"""Coordinates matrix operations without presentation logic."""

from src.model.matrix_operations import MatrixOperations


class MatrixController:
    def multiply(self, implementation, left, right):
        return MatrixOperations.multiply(left, right, implementation)
