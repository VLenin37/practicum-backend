import os
import pathlib
import re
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


class PracticeTasksTest(unittest.TestCase):
    def test_task_1_analyze_skills(self):
        result = run_solution("task_1_analyze_skills.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(
            result.stdout,
            "Доля питонистов, у которых есть наименее популярный навык (в %): 11\n"
            "Доля питонистов, у которых есть наиболее популярный навык (в %): 37\n",
        )

    def test_task_2_analyze_jobs(self):
        result = run_solution("task_2_analyze_jobs.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(
            result.stdout,
            "Общее число исследованных вакансий, в тысячах: 2727\n"
            "Вакансии для Python-разработчиков, в %: 22.11\n",
        )

    def test_task_3_dumplings_range(self):
        source = (SOLUTION_DIR / "task_3_dumplings.py").read_text(encoding="utf-8")
        self.assertIn("from random import randint as rnd", source)
        for _ in range(20):
            result = run_solution("task_3_dumplings.py")
            self.assertEqual(result.returncode, 0, msg=result.stderr)
            match = re.fullmatch(
                r"Оптимальным количеством пельменей на сегодня будет (\d+)\n",
                result.stdout,
            )
            self.assertIsNotNone(match, msg=result.stdout)
            self.assertGreaterEqual(int(match.group(1)), 10)
            self.assertLessEqual(int(match.group(1)), 20)

    def test_task_4_dumplings_accepts_range(self):
        source = (SOLUTION_DIR / "task_4_dumplings_range.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("def get_dumplings_recommendation(min_count, max_count):", source)
        self.assertIn("get_dumplings_recommendation(25, 30)", source)
        for _ in range(20):
            result = run_solution("task_4_dumplings_range.py")
            self.assertEqual(result.returncode, 0, msg=result.stderr)
            match = re.fullmatch(
                r"Оптимальным количеством пельменей на сегодня будет (\d+)\n",
                result.stdout,
            )
            self.assertIsNotNone(match, msg=result.stdout)
            self.assertGreaterEqual(int(match.group(1)), 25)
            self.assertLessEqual(int(match.group(1)), 30)

    def test_task_5_hello_world(self):
        result = run_solution("task_5_hello_world.py")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(result.stdout, "Hello, World!\n")
        source = (SOLUTION_DIR / "task_5_hello_world.py").read_text(encoding="utf-8")
        self.assertIn("return 'World!'", source)
        self.assertIn("world_text = say_world()", source)
        self.assertIn("print(result)", source)


if __name__ == "__main__":
    unittest.main()
