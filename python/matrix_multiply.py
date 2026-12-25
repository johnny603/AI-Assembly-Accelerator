"""Readable reference implementation for row-major matrices."""


def matrix_multiply(left, right):
    """Return left × right as nested lists after validating dimensions."""
    if not left:
        return []
    if any(len(row) != len(left[0]) for row in left):
        raise ValueError("left matrix rows must have equal lengths")
    if not right:
        if len(left[0]) != 0:
            raise ValueError("left columns must equal right rows")
        return [[] for _ in left]
    if any(len(row) != len(right[0]) for row in right):
        raise ValueError("right matrix rows must have equal lengths")
    if len(left[0]) != len(right):
        raise ValueError("left columns must equal right rows")

    rows, inner, columns = len(left), len(right), len(right[0])
    result = [[0.0] * columns for _ in range(rows)]
    for row in range(rows):
        for column in range(columns):
            total = 0.0
            for index in range(inner):
                total += float(left[row][index]) * float(right[index][column])
            result[row][column] = total
    return result
