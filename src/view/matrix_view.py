"""Human-readable matrix formatting."""


class MatrixView:
    @staticmethod
    def format(matrix):
        return "\n".join(
            "[" + "  ".join(f"{value:10.4f}" for value in row) + "]"
            for row in matrix.values
        ) or "[]"
