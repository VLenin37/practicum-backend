import contextlib
import datetime
import importlib.util
import io
import pathlib
import random
import re
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def load(filename):
    path = SOLUTION_DIR / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        spec.loader.exec_module(module)
    return module, output.getvalue()


class ValidationAndDaysTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validation, cls.validation_output = load("task_1_validate_records.py")
        random.seed(42)
        cls.days, cls.days_output = load("task_2_choose_days.py")

    def test_validation_demo_output(self):
        self.assertEqual(
            self.validation_output.splitlines(),
            [
                "Некорректный формат даты в записи: Акакій Башмачкинъ, 23 марта 1791 года",
                "Некорректный формат даты в записи: Яков Степанов, Двадцать шестое июля 1971",
                "Некорректный формат даты в записи: Евгений Женин, 5 декабря 1984",
                "Корректных записей: 2",
                "Некорректных записей: 3",
            ],
        )

    def test_validate_record(self):
        v = self.validation.validate_record
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertTrue(v("Иван", "01.01.2000"))
            self.assertTrue(v("Пётр", "31.12.1999"))
        self.assertEqual(buf.getvalue(), "")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertFalse(v("Иван", "2000-01-01"))
            self.assertFalse(v("Иван", "32.01.2000"))
        self.assertEqual(
            buf.getvalue().splitlines(),
            [
                "Некорректный формат даты в записи: Иван, 2000-01-01",
                "Некорректный формат даты в записи: Иван, 32.01.2000",
            ],
        )

    def test_process_people(self):
        p = self.validation.process_people
        self.assertEqual(p([]), {"good": 0, "bad": 0})
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            result = p([("A", "15.05.2020"), ("B", "5 мая 2020"), ("C", "01.02.2001")])
        self.assertEqual(result, {"good": 2, "bad": 1})
        self.assertIsInstance(result, dict)

    def test_choose_days_output(self):
        lines = self.days_output.splitlines()
        self.assertEqual(len(lines), 3)
        today = datetime.datetime.now()
        dates = []
        for index, line in enumerate(lines, start=1):
            match = re.fullmatch(
                rf"{index}-е занятие: (\d\d)\.(\d\d)\.(\d\d\d\d)", line
            )
            self.assertIsNotNone(match, msg=line)
            day, month, year = map(int, match.groups())
            self.assertEqual(month, today.month)
            self.assertEqual(year, today.year)
            self.assertGreaterEqual(day, 1)
            self.assertLessEqual(day, 15)
            dates.append(day)
        self.assertEqual(dates, sorted(dates))
        self.assertEqual(len(set(dates)), 3)

    def test_choose_days_is_random_and_in_range(self):
        seen = set()
        for _ in range(15):
            random.seed(_)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.days.choose_days()
            days = [
                int(re.search(r": (\d\d)\.", line).group(1))
                for line in buf.getvalue().splitlines()
            ]
            self.assertEqual(len(days), 3)
            self.assertEqual(days, sorted(days))
            self.assertTrue(all(1 <= d <= 15 for d in days))
            seen.add(tuple(days))
        self.assertGreater(len(seen), 1)
        self.assertEqual(datetime.MINYEAR, 1)


if __name__ == "__main__":
    unittest.main()
