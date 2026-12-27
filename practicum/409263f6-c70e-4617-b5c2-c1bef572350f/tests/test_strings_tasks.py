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


class StringsTasksTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.output = load_module("task_1_calc_harvest.py")

    def test_output_matches_template(self):
        self.assertEqual(
            self.output,
            "Общий вес урожая: 11550 кг. Оценённая стоимость урожая: 2021250.\n",
        )

    def test_calc_returns_tuple(self):
        result = self.module.calc(462, 25, 175)
        self.assertIsInstance(result, tuple)
        self.assertEqual(result, (11550, 2021250))

    def test_calc_other_values(self):
        self.assertEqual(self.module.calc(10, 20, 30), (200, 6000))
        self.assertEqual(self.module.calc(0, 25, 175), (0, 0))

    def test_f_string_used_in_source(self):
        source = (SOLUTION_DIR / "task_1_calc_harvest.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("f'", source)


if __name__ == "__main__":
    unittest.main()
