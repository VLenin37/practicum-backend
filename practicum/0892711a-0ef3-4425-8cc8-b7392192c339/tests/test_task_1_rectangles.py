import contextlib
import importlib.util
import io
import pathlib
import unittest

SOLUTION = (
    pathlib.Path(__file__).resolve().parents[1]
    / "solution"
    / "task_1_rectangles.py"
)


def load_solution():
    spec = importlib.util.spec_from_file_location("task_1_rectangles", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        spec.loader.exec_module(module)
    return module, buffer.getvalue()


class RectangleFunctionsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.demo_output = load_solution()

    def test_area_returns_product(self):
        self.assertEqual(self.module.get_rectangle_area(8, 4), 32)
        self.assertEqual(self.module.get_rectangle_area(5, 10), 50)

    def test_perimeter_returns_twice_sum(self):
        self.assertEqual(self.module.get_rectangle_perimeter(8, 4), 24)
        self.assertEqual(self.module.get_rectangle_perimeter(5, 10), 30)

    def test_functions_do_not_print(self):
        for func, args in (
            (self.module.get_rectangle_area, (3, 7)),
            (self.module.get_rectangle_perimeter, (3, 7)),
        ):
            with self.subTest(func=func.__name__):
                buffer = io.StringIO()
                with contextlib.redirect_stdout(buffer):
                    func(*args)
                self.assertEqual(buffer.getvalue(), "")

    def test_demo_output_format(self):
        self.assertEqual(self.demo_output, "Площадь: 50\nПериметр: 30\n")


if __name__ == "__main__":
    unittest.main()
