import ast
import contextlib
import importlib.util
import io
import math
import pathlib
import random
import unittest
from unittest import mock

SOLUTION = (
    pathlib.Path(__file__).resolve().parents[1]
    / "solution"
    / "task_1_factorial.py"
)


def load_solution(value):
    spec = importlib.util.spec_from_file_location("task_1_factorial", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    buffer = io.StringIO()
    with mock.patch.object(random, "randint", return_value=value):
        with contextlib.redirect_stdout(buffer):
            spec.loader.exec_module(module)
    return module, buffer.getvalue()


class FactorialTaskTest(unittest.TestCase):
    def test_imports_and_aliases(self):
        tree = ast.parse(SOLUTION.read_text(encoding="utf-8"))
        imports = {
            (node.module, alias.name, alias.asname)
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom)
            for alias in node.names
        }
        self.assertIn(("math", "factorial", "fact"), imports)
        self.assertTrue(
            ("random", "randint", "rnd") in imports
            or ("random", "randrange", "rnd") in imports
        )

    def test_factorial_output_for_various_values(self):
        for value, expected in (
            (1, 1),
            (5, 120),
            (10, math.factorial(10)),
        ):
            with self.subTest(value=value):
                _, output = load_solution(value)
                self.assertEqual(
                    output,
                    f"Факториал {value} равен {expected}\n",
                )

    def test_import_spacing(self):
        source = SOLUTION.read_text(encoding="utf-8")
        imports_end = source.index('print("Факториал"')
        imports_part = source[:imports_end]
        self.assertIn("from random import randint as rnd\n\n\n", imports_part)


if __name__ == "__main__":
    unittest.main()
