import contextlib
import importlib.util
import io
import pathlib
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


class FindMaxEvenNumberTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = SOLUTION_DIR / "find_max_even_number.py"
        spec = importlib.util.spec_from_file_location("find_max_even_number", path)
        cls.module = importlib.util.module_from_spec(spec)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            spec.loader.exec_module(cls.module)
        cls.output = output.getvalue()

    def test_examples_from_task(self):
        func = self.module.find_max_even_number
        self.assertEqual(func([1, 2, 3, 4, 5]), 4)
        self.assertEqual(func([10, 8, 6, 4, 2]), 10)
        self.assertEqual(func([2, 12, 85, 0, 6]), 12)

    def test_other_cases(self):
        func = self.module.find_max_even_number
        self.assertEqual(func([1, 3, 5]), 0)
        self.assertEqual(func([]), 0)
        self.assertEqual(func([-4, -2, 3]), 0)
        self.assertEqual(func([7, 100, 98, 101]), 100)
        self.assertEqual(func([0]), 0)
        self.assertEqual(func([12, 12]), 12)

    def test_result_is_int(self):
        result = self.module.find_max_even_number([1, 2, 3, 4, 5])
        self.assertIsInstance(result, int)

    def test_annotations(self):
        func = self.module.find_max_even_number
        self.assertIn("numbers", func.__annotations__)
        self.assertIn("return", func.__annotations__)
        self.assertEqual(func.__annotations__["numbers"], list[int])
        self.assertIs(func.__annotations__["return"], int)

    def test_demo_print(self):
        self.assertEqual(self.output, "Максимальное чётное число: 4\n")

    def test_source_is_clean(self):
        source = (
            SOLUTION_DIR / "find_max_even_number.py"
        ).read_text(encoding="utf-8")
        self.assertNotIn("math", source)
        self.assertNotIn("CurrentMax", source)
        self.assertNotIn("min(", source)
        for line in source.splitlines():
            self.assertLessEqual(len(line), 79, msg=line)


if __name__ == "__main__":
    unittest.main()
