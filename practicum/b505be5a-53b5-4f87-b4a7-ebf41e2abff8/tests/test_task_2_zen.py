import pathlib
import subprocess
import sys
import unittest

SOLUTION = (
    pathlib.Path(__file__).resolve().parents[1]
    / "solution"
    / "task_2_zen.py"
)


class ZenModuleTest(unittest.TestCase):
    def test_solution_imports_this(self):
        source = SOLUTION.read_text(encoding="utf-8")
        code_lines = [
            line.strip()
            for line in source.splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        self.assertEqual(code_lines, ["import this"])

    def test_running_solution_prints_zen_of_python(self):
        result = subprocess.run(
            [sys.executable, str(SOLUTION)],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("The Zen of Python", result.stdout)


if __name__ == "__main__":
    unittest.main()
