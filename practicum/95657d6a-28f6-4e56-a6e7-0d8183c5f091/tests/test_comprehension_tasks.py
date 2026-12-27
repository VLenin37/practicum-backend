import contextlib
import importlib.util
import io
import pathlib
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def load_module(filename):
    path = SOLUTION_DIR / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        spec.loader.exec_module(module)
    return module, output.getvalue()


class ComprehensionTasksTest(unittest.TestCase):
    def test_task_1_loop_demo(self):
        module, output = load_module("task_1_corrected_yields_loop.py")
        self.assertEqual(output, "[166.0, 106.2, 125.5, 115.0]\n")
        self.assertEqual(
            module.corrected_fruit_yields, [166.0, 106.2, 125.5, 115.0]
        )

    def test_task_2_comprehension_demo(self):
        module, output = load_module("task_2_corrected_yields_comprehension.py")
        self.assertEqual(output, "[166.0, 106.2, 125.5, 115.0]\n")
        self.assertEqual(
            module.corrected_fruit_yields, [166.0, 106.2, 125.5, 115.0]
        )

    def test_task_2_source_is_comprehension(self):
        source = (SOLUTION_DIR / "task_2_corrected_yields_comprehension.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("[yield_value + 1.2 for yield_value in fruit_yields]", source)
        self.assertNotIn("\nfor ", source)

    def test_task_3_squares(self):
        module, output = load_module("task_3_squares_range.py")
        self.assertEqual(output, "[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]\n")
        self.assertEqual(
            module.numbers, [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
        )

    def test_task_3_source_uses_comprehension_with_range(self):
        source = (SOLUTION_DIR / "task_3_squares_range.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("for number in range(", source)


if __name__ == "__main__":
    unittest.main()
