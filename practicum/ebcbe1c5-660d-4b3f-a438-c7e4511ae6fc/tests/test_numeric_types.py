import ast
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


class NumericTypesTest(unittest.TestCase):
    def test_task_1_expression_uses_each_number_once_and_prints_64(self):
        path = SOLUTION_DIR / "task_1_arithmetic_64.py"
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)
        result_assignment = next(
            node
            for node in tree.body
            if isinstance(node, ast.Assign)
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id == "result"
        )
        numbers = sorted(
            node.value
            for node in ast.walk(result_assignment.value)
            if isinstance(node, ast.Constant) and isinstance(node.value, int)
        )
        self.assertEqual(numbers, [1, 2, 4, 8, 16])
        result = run_solution("task_1_arithmetic_64.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(result.stdout, "64\n")

    def test_task_2_time_conversion_output(self):
        result = run_solution("task_2_time_conversion.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(
            result.stdout,
            "424562 секунд - это\n"
            "Суток: 4\n"
            "Часов: 21\n"
            "Минут: 56\n"
            "Секунд: 2\n",
        )


if __name__ == "__main__":
    unittest.main()
