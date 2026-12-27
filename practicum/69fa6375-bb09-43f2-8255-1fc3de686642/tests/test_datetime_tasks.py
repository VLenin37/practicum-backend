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


class DateTimeTasksTest(unittest.TestCase):
    def test_birthday_format_output(self):
        _, output = load_module("task_1_birthday_format.py")
        self.assertEqual(output, "День рождения: 08.06\n")

    def test_difference_in_days_demo(self):
        module, output = load_module("task_2_difference_in_days.py")
        self.assertEqual(module.difference, 146)
        self.assertIsInstance(module.difference, int)
        self.assertEqual(
            output,
            "От начала посевной до начала сбора урожая прошло 146 дней.\n",
        )

    def test_difference_in_days_function(self):
        module, _ = load_module("task_2_difference_in_days.py")
        self.assertEqual(
            module.get_difference_in_days(
                "2008/06/10 07:15:00", "2008/09/19 20:35:00"
            ),
            101,
        )
        self.assertEqual(
            module.get_difference_in_days(
                "2019/05/10 11:26:31", "2019/10/04 10:01:19"
            ),
            146,
        )
        self.assertEqual(
            module.get_difference_in_days(
                "2024/01/01 00:00:00", "2024/01/01 23:59:59"
            ),
            0,
        )
        self.assertIsInstance(
            module.get_difference_in_days(
                "2024/01/01 00:00:00", "2024/01/03 00:00:00"
            ),
            int,
        )


if __name__ == "__main__":
    unittest.main()
