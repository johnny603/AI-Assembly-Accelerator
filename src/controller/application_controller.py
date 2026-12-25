"""Top-level console application flow."""

from src.controller.benchmark_controller import BenchmarkController
from src.controller.matrix_controller import MatrixController
from src.model.matrix import Matrix
from src.view.console_view import ConsoleView


class ApplicationController:
    def __init__(self, view=None, matrix_controller=None, benchmark_controller=None):
        self.view = view or ConsoleView()
        self.matrix_controller = matrix_controller or MatrixController()
        self.benchmark_controller = benchmark_controller or BenchmarkController()

    def run(self):
        while True:
            choice = self.view.show_menu()
            try:
                if choice == "1":
                    self._multiply_demo()
                elif choice == "2":
                    self.benchmark_controller.run()
                elif choice == "0":
                    return
                else:
                    self.view.show_error("select 1, 2, or 0")
            except (ValueError, RuntimeError, OSError) as error:
                self.view.show_error(str(error))

    def _multiply_demo(self):
        left = Matrix.from_nested([[1, 2, 3], [4, 5, 6]])
        right = Matrix.from_nested([[7, 8], [9, 10], [11, 12]])
        implementation = self.view.choose_implementation()
        result = self.matrix_controller.multiply(implementation, left, right)
        self.view.show_product(left, right, result, implementation)
