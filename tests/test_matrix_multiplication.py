import unittest

from src.controller.matrix_controller import MatrixController
from src.model.matrix import Matrix
from src.model.matrix_operations import MatrixOperations
from src.model.matrix_validator import MatrixValidator


class MatrixMultiplicationTests(unittest.TestCase):
    def assertMatrixEqual(self, actual, expected):
        self.assertEqual((actual.rows, actual.cols), (len(expected), len(expected[0]) if expected else 0))
        for actual_row, expected_row in zip(actual.values, expected):
            for actual_value, expected_value in zip(actual_row, expected_row):
                self.assertAlmostEqual(actual_value, expected_value, places=10)

    def test_basic_two_by_two(self):
        left = Matrix.from_nested([[1, 2], [3, 4]])
        right = Matrix.from_nested([[5, 6], [7, 8]])
        self.assertMatrixEqual(
            MatrixOperations.multiply(left, right), [[19, 22], [43, 50]]
        )

    def test_rectangular_multiplication(self):
        left = Matrix.from_nested([[1, 2, 3], [4, 5, 6]])
        right = Matrix.from_nested([[7, 8], [9, 10], [11, 12]])
        self.assertMatrixEqual(
            MatrixOperations.multiply(left, right), [[58, 64], [139, 154]]
        )

    def test_identity_matrix(self):
        matrix = Matrix.from_nested([[2, -3], [4, 5]])
        identity = Matrix.from_nested([[1, 0], [0, 1]])
        self.assertMatrixEqual(MatrixOperations.multiply(matrix, identity), matrix.values)

    def test_zero_matrix(self):
        left = Matrix.from_nested([[1, 2], [3, 4]])
        zero = Matrix.from_nested([[0, 0], [0, 0]])
        self.assertMatrixEqual(MatrixOperations.multiply(left, zero), [[0, 0], [0, 0]])

    def test_negative_numbers(self):
        left = Matrix.from_nested([[-1, 2]])
        right = Matrix.from_nested([[3], [-4]])
        self.assertMatrixEqual(MatrixOperations.multiply(left, right), [[-11]])

    def test_incompatible_dimensions_rejected(self):
        with self.assertRaisesRegex(ValueError, "cannot multiply"):
            MatrixOperations.multiply(
                Matrix.from_nested([[1, 2]]), Matrix.from_nested([[1, 2]])
            )

    def test_empty_matrix_shapes(self):
        empty = Matrix.from_nested([], columns=3)
        self.assertEqual((empty.rows, empty.cols, empty.values), (0, 3, ()))
        result = MatrixOperations.multiply(
            empty, Matrix.from_nested([[1], [2], [3]])
        )
        self.assertEqual((result.rows, result.cols, result.values), (0, 1, ()))
        with self.assertRaisesRegex(ValueError, "cannot multiply"):
            MatrixOperations.multiply(
                Matrix.from_nested([]), Matrix.from_nested([[1]])
            )

    def test_matrix_validation(self):
        with self.assertRaisesRegex(ValueError, "columns"):
            Matrix(2, 2, ((1, 2), (3,)))
        with self.assertRaisesRegex(ValueError, "finite"):
            Matrix.from_nested([[float("nan")]])
        with self.assertRaisesRegex(ValueError, "non-negative"):
            Matrix(-1, 0, ())
        MatrixValidator.validate_multiplication(
            Matrix.from_nested([[1]]), Matrix.from_nested([[2]])
        )

    def test_c_and_assembly_match_reference(self):
        left = Matrix.from_nested([[1.25, -2.0, 3.5], [4.0, 0.5, -1.0]])
        right = Matrix.from_nested([[2.0, -3.0], [0.25, 4.0], [-2.0, 1.5]])
        reference = MatrixOperations.multiply(left, right, "python")
        for implementation in ("c", "assembly"):
            with self.subTest(implementation=implementation):
                result = MatrixOperations.multiply(left, right, implementation)
                for actual_row, reference_row in zip(result.values, reference.values):
                    for actual, expected in zip(actual_row, reference_row):
                        self.assertAlmostEqual(actual, expected, places=10)

    def test_native_empty_output(self):
        left = Matrix.from_nested([], columns=3)
        right = Matrix.from_nested([[1], [2], [3]])
        for implementation in ("c", "assembly"):
            with self.subTest(implementation=implementation):
                result = MatrixOperations.multiply(left, right, implementation)
                self.assertEqual((result.rows, result.cols, result.values), (0, 1, ()))

    def test_controller_delegates_to_model_operations(self):
        result = MatrixController().multiply(
            "python", Matrix.from_nested([[2]]), Matrix.from_nested([[3]])
        )
        self.assertEqual(result.values, ((6.0,),))


if __name__ == "__main__":
    unittest.main()
