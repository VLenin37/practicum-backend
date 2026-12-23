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


class ErrorFixesTest(unittest.TestCase):
    def assert_program_output(self, filename, expected):
        result = run_solution(filename)
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(result.stdout, expected)

    def test_task_1_name_error(self):
        self.assert_program_output(
            "task_1_name_error.py",
            "Красная смородина\n",
        )

    def test_task_2_syntax_plus(self):
        self.assert_program_output(
            "task_2_syntax_plus.py",
            "Огурец рассол\n",
        )

    def test_task_3_unclosed_call(self):
        self.assert_program_output(
            "task_3_unclosed_call.py",
            "Огурец рассол\n",
        )

    def test_task_4_multiline_call(self):
        self.assert_program_output(
            "task_4_multiline_call.py",
            "Огурец рассол\nВсе в сборе!\n",
        )

    def test_task_5_type_error_int(self):
        self.assert_program_output(
            "task_5_type_error_int.py",
            "В ответе можно получить 600, а можно и 100500!\n600\n",
        )

    def test_task_6_type_conversion(self):
        self.assert_program_output(
            "task_6_type_conversion.py",
            "В ответе можно получить 600, а можно и 100500!\n100500\n",
        )
        source = (SOLUTION_DIR / "task_6_type_conversion.py").read_text(
            encoding="utf-8"
        )
        self.assertEqual(
            source.splitlines()[:2],
            ["tomato_quantity = 100", "apple_quantity = '500'"],
        )


if __name__ == "__main__":
    unittest.main()
