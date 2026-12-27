import contextlib
import io
import pathlib
import random
import re
import unittest
from unittest import mock

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def run_tea_solution(cooling_sequence):
    source = (SOLUTION_DIR / "task_1_tea_temperature.py").read_text(
        encoding="utf-8"
    )
    cycle = list(cooling_sequence)

    def fake_randint(start, end):
        assert (start, end) == (1, 3)
        return cycle.pop(0) if cycle else 3

    namespace = {"__name__": "__main__"}
    output = io.StringIO()
    with mock.patch.object(random, "randint", side_effect=fake_randint):
        with contextlib.redirect_stdout(output):
            exec(compile(source, "task_1_tea_temperature.py", "exec"), namespace)
    return namespace, output.getvalue()


class WhileTasksTest(unittest.TestCase):
    def test_output_structure_and_temperature_dynamics(self):
        namespace, output = run_tea_solution([1, 2, 3] * 20)
        lines = output.splitlines()
        self.assertEqual(len(lines) % 2, 1)
        self.assertEqual(lines[-1], "Время пить чай!")
        self.assertGreater(len(lines), 1)

        temperature = 85
        for index in range(0, len(lines) - 1, 2):
            self.assertEqual(lines[index], "Прошла минута.")
            match = re.fullmatch(
                r"Чай остыл ещё на (\d) °C\. Текущая температура: (\d+) °C",
                lines[index + 1],
            )
            self.assertIsNotNone(match, msg=lines[index + 1])
            cooling = int(match.group(1))
            claimed_temperature = int(match.group(2))
            self.assertIn(cooling, (1, 2, 3))
            temperature -= cooling
            self.assertEqual(claimed_temperature, temperature)
        self.assertLessEqual(temperature, 60)
        self.assertGreater(temperature, 56)
        self.assertEqual(namespace["current_temperature"], temperature)

    def test_exact_steps_with_deterministic_cooling(self):
        # 85 - 3 = 82, 82 - 3 = 79, 79 - 3 = 76, 76 - 3 = 73,
        # 73 - 3 = 70, 70 - 3 = 67, 67 - 3 = 64, 64 - 3 = 61,
        # 61 - 3 = 58 <= 60 — цикл останавливается.
        _, output = run_tea_solution([3] * 20)
        lines = output.splitlines()
        self.assertEqual(len(lines), 9 * 2 + 1)
        self.assertEqual(
            lines[0:4],
            [
                "Прошла минута.",
                "Чай остыл ещё на 3 °C. Текущая температура: 82 °C",
                "Прошла минута.",
                "Чай остыл ещё на 3 °C. Текущая температура: 79 °C",
            ],
        )
        self.assertEqual(
            lines[-3:],
            [
                "Прошла минута.",
                "Чай остыл ещё на 3 °C. Текущая температура: 58 °C",
                "Время пить чай!",
            ],
        )

    def test_stops_exactly_at_60(self):
        # 85 -> 82 -> 79 -> 76 -> 73 -> 70 -> 67 -> 64 -> 61 -> 58 (drop 3)
        # Проверим граничный случай: 63 -> 60.
        _, output = run_tea_solution([1, 2, 3] * 20)
        lines = output.splitlines()
        temperatures = [
            int(re.search(r"Текущая температура: (\d+) °C", line).group(1))
            for line in lines[1:-1:2]
        ]
        self.assertTrue(all(value > 60 for value in temperatures[:-1]))
        self.assertLessEqual(temperatures[-1], 60)

    def test_source_uses_while(self):
        source = (SOLUTION_DIR / "task_1_tea_temperature.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("while current_temperature > 60:", source)
        self.assertIn("randint(1, 3)", source)


if __name__ == "__main__":
    unittest.main()
