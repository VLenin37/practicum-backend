import ast
import contextlib
import importlib.util
import io
import pathlib
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def load_module():
    path = SOLUTION_DIR / "task_1_get_season.py"
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(module)
    return module


class GetSeasonTest(unittest.TestCase):
    def test_uses_if_elif_else_chain(self):
        source = (SOLUTION_DIR / "task_1_get_season.py").read_text(encoding="utf-8")
        tree = ast.parse(source)
        func = next(
            node
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "get_season"
        )
        if_node = next(node for node in func.body if isinstance(node, ast.If))
        branches = 1
        current = if_node
        while current.orelse and len(current.orelse) == 1 and isinstance(current.orelse[0], ast.If):
            branches += 1
            current = current.orelse[0]
        self.assertGreaterEqual(branches, 12)
        self.assertTrue(current.orelse)

    def test_all_months(self):
        module = load_module()
        expected = {
            "декабрь": "зима",
            "январь": "зима",
            "февраль": "зима",
            "март": "весна",
            "апрель": "весна",
            "май": "весна",
            "июнь": "лето",
            "июль": "лето",
            "август": "лето",
            "сентябрь": "осень",
            "октябрь": "осень",
            "ноябрь": "осень",
        }
        for month, season in expected.items():
            with self.subTest(month=month):
                self.assertEqual(module.get_season(month), season)

    def test_invalid_values(self):
        module = load_module()
        for value in ("оКтЯбРь", "новогодырь", "котик", "", "мартобрь"):
            with self.subTest(value=value):
                self.assertEqual(module.get_season(value), "Ошибка в написании месяца!")


if __name__ == "__main__":
    unittest.main()
