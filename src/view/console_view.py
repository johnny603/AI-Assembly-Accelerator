"""Console menus and output."""

from .matrix_view import MatrixView


class ConsoleView:
    def show_menu(self):
        print("\nAI Matrix Multiplication Accelerator")
        print("1. Multiply demonstration matrices")
        print("2. Run implementation benchmarks")
        print("0. Exit")
        return input("Select an option: ").strip()

    def choose_implementation(self):
        print("Implementations: python, c, assembly")
        return input("Choose implementation: ").strip().lower()

    @staticmethod
    def show_product(left, right, result, implementation):
        print(f"\nA ({left.rows}x{left.cols}):\n{MatrixView.format(left)}")
        print(f"\nB ({right.rows}x{right.cols}):\n{MatrixView.format(right)}")
        print(f"\nA × B using {implementation}:\n{MatrixView.format(result)}")

    @staticmethod
    def show_error(message):
        print(f"Error: {message}")
