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


class RangeTasksTest(unittest.TestCase):
    def test_task_1_houses_range(self):
        module, output = load_module("task_1_houses_range.py")
        self.assertIsInstance(module.houses, range)
        self.assertEqual(module.houses, range(2, 16, 2))
        self.assertEqual(list(module.houses), [2, 4, 6, 8, 10, 12, 14])
        self.assertEqual(
            output,
            "Номера домов по чётной стороне: [2, 4, 6, 8, 10, 12, 14]\n",
        )

    def test_task_2_planting_plan_demo(self):
        _, output = load_module("task_2_planting_plan.py")
        self.assertEqual(output, "[2, 4, 6, 8]\n")

    def test_task_2_planting_plan_different_rows(self):
        module, _ = load_module("task_2_planting_plan.py")
        func = module.planting_plan
        self.assertEqual(func(4), [2, 4, 6, 8])
        self.assertIsInstance(func(4), list)
        self.assertEqual(func(1), [2])
        self.assertEqual(func(2), [2, 4])
        self.assertEqual(func(0), [])
        self.assertEqual(func(10), [2, 4, 6, 8, 10, 12, 14, 16, 18, 20])


if __name__ == "__main__":
    unittest.main()
