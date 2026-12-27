import contextlib
import importlib.util
import io
import pathlib
import random
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def load_module(filename, seed=42):
    path = SOLUTION_DIR / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    output = io.StringIO()
    random.seed(seed)
    with contextlib.redirect_stdout(output):
        spec.loader.exec_module(module)
    return module, output.getvalue()


class HarvestPlotsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.output = load_module("task_1_harvest_plots.py")

    def test_harvest_shape_and_ranges(self):
        harvest = self.module.harvest
        self.assertIsInstance(harvest, list)
        self.assertEqual(len(harvest), 3)
        for plot in harvest:
            self.assertIsInstance(plot, list)
            self.assertEqual(len(plot), 3)
            for value in plot:
                self.assertIsInstance(value, int)
                self.assertGreaterEqual(value, 5)
                self.assertLessEqual(value, 20)

    def test_total_harvest(self):
        func = self.module.total_harvest
        self.assertEqual(func([[1, 2, 3], [3, 2, 4], [1, 1, 1]]), 18)
        self.assertEqual(func(self.module.harvest), sum(map(sum, self.module.harvest)))
        self.assertEqual(func([[5], [7]]), 12)

    def test_average_harvest_per_plot(self):
        func = self.module.average_harvest_per_plot
        self.assertEqual(func([[1, 2, 3], [3, 2, 4], [1, 1, 1]]), [2.0, 3.0, 1.0])
        expected = [sum(plot) / 3 for plot in self.module.harvest]
        self.assertEqual(func(self.module.harvest), expected)

    def test_demo_output(self):
        lines = self.output.splitlines()
        self.assertEqual(len(lines), 3)
        self.assertTrue(
            lines[0].startswith("Урожай с каждой грядки на каждом участке: ")
        )
        self.assertEqual(
            lines[1],
            "Общий урожай со всех участков: "
            + str(self.module.total_harvest(self.module.harvest)),
        )
        self.assertEqual(
            lines[2],
            "Средний урожай с каждого участка: "
            + str(self.module.average_harvest_per_plot(self.module.harvest)),
        )

    def test_source_uses_nested_comprehension(self):
        source = (SOLUTION_DIR / "task_1_harvest_plots.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("for _ in range(3)] for _ in range(3)]", source)
        self.assertIn("random.randint(5, 20)", source)


if __name__ == "__main__":
    unittest.main()
