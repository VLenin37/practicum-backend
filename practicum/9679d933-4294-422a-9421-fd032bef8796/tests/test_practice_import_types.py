import contextlib
import importlib.util
import io
import pathlib
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def load_module(filename):
    path = SOLUTION_DIR / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        spec.loader.exec_module(module)
    return module, output.getvalue()


class PracticeImportTypesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.day_module, cls.day_output = load_module("task_1_day_after_tomorrow.py")
        cls.results_module, cls.results_output = load_module("task_2_results.py")

    def test_weekday_names(self):
        expected = [
            "понедельник",
            "вторник",
            "среда",
            "четверг",
            "пятница",
            "суббота",
            "воскресенье",
        ]
        for number, name in enumerate(expected):
            self.assertEqual(
                self.day_module.get_weekday_name(number),
                name,
            )

    def test_day_after_tomorrow(self):
        func = self.day_module.get_day_after_tomorrow
        self.assertEqual(
            func("2024-01-01"),
            "Сегодня 2024-01-01, понедельник, а послезавтра - среда.",
        )
        self.assertEqual(
            func("2024-01-06"),
            "Сегодня 2024-01-06, суббота, а послезавтра - понедельник.",
        )
        self.assertEqual(
            func("2024-02-28"),
            "Сегодня 2024-02-28, среда, а послезавтра - пятница.",
        )
        self.assertEqual(
            func("2023-12-31"),
            "Сегодня 2023-12-31, воскресенье, а послезавтра - вторник.",
        )

    def test_day_after_tomorrow_demo_output(self):
        self.assertEqual(
            self.day_output,
            "Сегодня 2024-01-01, понедельник, а послезавтра - среда.\n"
            "Сегодня 2024-01-02, вторник, а послезавтра - четверг.\n"
            "Сегодня 2024-01-03, среда, а послезавтра - пятница.\n"
            "Сегодня 2024-01-04, четверг, а послезавтра - суббота.\n"
            "Сегодня 2024-01-05, пятница, а послезавтра - воскресенье.\n"
            "Сегодня 2024-01-06, суббота, а послезавтра - понедельник.\n",
        )

    def test_results_winner(self):
        self.assertEqual(
            self.results_module.get_results("02:02:02", "02:02:02"),
            "Вы пробежали за 02:02:02 и победили!",
        )

    def test_results_lagging(self):
        func = self.results_module.get_results
        self.assertEqual(
            func("02:02:02", "03:04:05"),
            "Вы пробежали за 03:04:05 с отставанием от лидера на 1:02:03.",
        )
        self.assertEqual(
            func("10:38:42", "10:52:00"),
            "Вы пробежали за 10:52:00 с отставанием от лидера на 0:13:18.",
        )

    def test_results_demo_output(self):
        self.assertEqual(
            self.results_output,
            "Вы пробежали за 02:02:02 и победили!\n"
            "Вы пробежали за 03:04:05 с отставанием от лидера на 1:02:03.\n",
        )


if __name__ == "__main__":
    unittest.main()
