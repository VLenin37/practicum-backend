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


class TupleTasksTest(unittest.TestCase):
    def test_task_1_tuple_index(self):
        module, output = load_module("task_1_tuple_index.py")
        self.assertIsInstance(module.vegetables, tuple)
        self.assertEqual(output, "Кабачки\n")

    def test_task_2_reversed_sort(self):
        module, output = load_module("task_2_reversed_sort.py")
        self.assertEqual(output, "210\n200\n190\n")
        result = module.reversed_sort(module.apple_tree_yields)
        self.assertIsInstance(result, tuple)
        self.assertEqual(
            result,
            (210, 200, 190, 150, 150, 150, 140, 130, 120, 110, 90),
        )
        self.assertEqual(
            module.apple_tree_yields,
            (150, 210, 90, 120, 140, 190, 130, 150, 110, 200, 150),
        )

    def test_task_3_assess_yield_demo(self):
        module, output = load_module("task_3_assess_yield.py")
        self.assertEqual(output, "10.0 кг. Урожай будет так себе.\n")
        self.assertEqual(module.total_weight, 10.0)
        self.assertEqual(module.rating, "Урожай будет так себе.")

    def test_task_3_assess_yield_returns_tuple_and_boundaries(self):
        module, _ = load_module("task_3_assess_yield.py")
        func = module.assess_yield
        self.assertEqual(func(50, 200), (10.0, "Урожай будет так себе."))
        self.assertEqual(func(100, 1000), (100.0, "Ожидается хороший урожай."))
        self.assertEqual(func(101, 1000), (101.0, "Ожидается отличный урожай."))
        self.assertEqual(func(51, 1000), (51.0, "Ожидается хороший урожай."))
        self.assertEqual(func(50, 1000), (50.0, "Урожай будет так себе."))
        self.assertEqual(func(1, 1000), (1.0, "Урожай будет так себе."))
        self.assertEqual(func(0, 1000), (0.0, "Урожая не будет."))
        self.assertIsInstance(func(50, 200), tuple)


if __name__ == "__main__":
    unittest.main()
