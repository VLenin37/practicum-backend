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


class BranchingQuizzesTest(unittest.TestCase):
    def test_rectangle_area_condition_is_true(self):
        namespace = {}
        source = (
            SOLUTION_DIR / "task_1_rectangle_area_condition.py"
        ).read_text(encoding="utf-8")
        exec(compile(source, "task_1_rectangle_area_condition.py", "exec"), namespace)
        self.assertLess(namespace["area_1"], namespace["area_2"])
        result = run_solution("task_1_rectangle_area_condition.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(
            result.stdout,
            "Площадь первой грядки меньше второй!\n"
            "Сравнение грядок завершено!\n",
        )

    def test_dice_nested_conditions_output(self):
        result = run_solution("task_2_dice_indentation.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(
            result.stdout,
            "Выпало 1, 2 или 3!\n"
            "Выпало 2 или 3!\n"
            "Это двойка!\n",
        )


if __name__ == "__main__":
    unittest.main()
