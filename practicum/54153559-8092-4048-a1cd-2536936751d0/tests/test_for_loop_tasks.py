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


class ForLoopTasksTest(unittest.TestCase):
    def test_task_1_yields_report(self):
        module, output = load_module("task_1_yields_report.py")
        self.assertEqual(
            output,
            "Помидоры: урожайность - 65000 кг на гектар.\n"
            "Огурцы: урожайность - 43000 кг на гектар.\n"
            "Баклажаны: урожайность - 28000 кг на гектар.\n"
            "Перец: урожайность - 22000 кг на гектар.\n"
            "Капуста: урожайность - 35000 кг на гектар.\n",
        )
        self.assertEqual(
            module.vegetables,
            ["Помидоры", "Огурцы", "Баклажаны", "Перец", "Капуста"],
        )
        self.assertEqual(module.vegetable_yields, [6.5, 4.3, 2.8, 2.2, 3.5])

    def test_source_uses_for_and_range(self):
        source = (SOLUTION_DIR / "task_1_yields_report.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("for index in range(len(vegetable_yields)):", source)


if __name__ == "__main__":
    unittest.main()
