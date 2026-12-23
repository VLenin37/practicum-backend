import ast
import contextlib
import importlib.util
import io
import os
import pathlib
import subprocess
import sys
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def run_solution(filename):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, str(SOLUTION_DIR / filename)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )


def load_functions(filename, names):
    path = SOLUTION_DIR / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(module)
    return module


class PracticeSimpleTypesTest(unittest.TestCase):
    def test_task_1_solve_expression(self):
        source = (SOLUTION_DIR / "task_1_solve_expression.py").read_text(
            encoding="utf-8"
        )
        tree = ast.parse(source)
        funcs = [
            node
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "solve_expression"
        ]
        self.assertEqual(len(funcs), 1)
        module = load_functions("task_1_solve_expression.py", ["solve_expression"])
        self.assertIs(module.solve_expression(), True)
        result = run_solution("task_1_solve_expression.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(result.stdout, "Верно посчитано? True\n")

    def test_task_2_compare_chain(self):
        source = (SOLUTION_DIR / "task_2_compare.py").read_text(encoding="utf-8")
        tree = ast.parse(source)
        func = next(
            node
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "compare"
        )
        assignment = next(
            node
            for node in func.body
            if isinstance(node, ast.Assign)
            and isinstance(node.value, ast.Compare)
        )
        self.assertEqual(len(assignment.value.ops), 4)
        numbers = [assignment.value.left.value] + [
            item.value
            for item in assignment.value.comparators
            if isinstance(item, ast.Constant)
        ]
        self.assertEqual(numbers, [2, 9, 9, 4, 1])
        module = load_functions("task_2_compare.py", ["compare"])
        self.assertIs(module.compare(), True)
        result = run_solution("task_2_compare.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(result.stdout, "Верно? True\n")


if __name__ == "__main__":
    unittest.main()
