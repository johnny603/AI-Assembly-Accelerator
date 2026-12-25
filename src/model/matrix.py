"""A validated, immutable, row-major matrix of double-precision values."""

from dataclasses import dataclass

from .matrix_validator import MatrixValidator


@dataclass(frozen=True)
class Matrix:
    rows: int
    cols: int
    values: tuple

    def __post_init__(self):
        normalized = tuple(tuple(row) for row in self.values)
        MatrixValidator.validate_data(self.rows, self.cols, normalized)
        object.__setattr__(
            self, "values", tuple(tuple(float(value) for value in row) for row in normalized)
        )

    @classmethod
    def from_nested(cls, values, *, columns=None):
        rows = len(values)
        if rows:
            columns = len(values[0])
        elif columns is None:
            columns = 0
        return cls(rows, columns, values)

    def flattened(self):
        return tuple(value for row in self.values for value in row)

    def to_nested(self):
        return [list(row) for row in self.values]
