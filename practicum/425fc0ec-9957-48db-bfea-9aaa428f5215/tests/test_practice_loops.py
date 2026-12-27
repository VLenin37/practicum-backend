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


def call_and_capture(func, *args):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        result = func(*args)
    return result, output.getvalue()


class PracticeLoopsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pack_module, cls.pack_output = load_module(
            "task_1_print_pack_report.py"
        )
        cls.canisters_module, cls.canisters_output = load_module(
            "task_2_count_canisters.py"
        )
        cls.table_module, cls.table_output = load_module(
            "task_3_multiplication_table.py"
        )
        cls.results_module, cls.results_output = load_module(
            "task_4_analyze_results.py"
        )
        cls.winner_module, cls.winner_output = load_module(
            "task_5_analyze_results_winner.py"
        )

    def test_task_1_demo_output_for_31(self):
        lines = self.pack_output.splitlines()
        self.assertEqual(len(lines), 31)
        self.assertEqual(lines[0], "31 - не заказываем!")
        self.assertEqual(lines[1], "30 - расфасуем по 3 или по 5")
        self.assertIn("25 - расфасуем по 5", lines)
        self.assertIn("27 - расфасуем по 3", lines)
        self.assertEqual(lines[-1], "1 - не заказываем!")

    def test_task_1_print_pack_report_examples(self):
        func = self.pack_module.print_pack_report
        result, output = call_and_capture(func, 6)
        self.assertIsNone(result)
        self.assertEqual(
            output,
            "6 - расфасуем по 3\n"
            "5 - расфасуем по 5\n"
            "4 - не заказываем!\n"
            "3 - расфасуем по 3\n"
            "2 - не заказываем!\n"
            "1 - не заказываем!\n",
        )
        _, output = call_and_capture(func, 15)
        self.assertEqual(
            output.splitlines()[:2],
            ["15 - расфасуем по 3 или по 5", "14 - не заказываем!"],
        )
        self.assertEqual(output.splitlines()[-1], "1 - не заказываем!")

    def test_task_2_demo_output(self):
        self.assertEqual(self.canisters_output, "Нужно канистр: 3\n")

    def test_task_2_count_canisters_cases(self):
        func = self.canisters_module.count_canisters
        self.assertEqual(func([26, 28, 30, 31, 29, 31, 28, 26]), 3)
        self.assertEqual(func([30, 31, 32]), 3)
        self.assertEqual(func([29, 29, 29]), 0)
        self.assertEqual(func([30]), 1)
        self.assertEqual(func([]), 0)

    def test_task_3_multiplication_table(self):
        result, output = call_and_capture(
            self.table_module.print_multiplication_table
        )
        self.assertIsNone(result)
        expected_lines = []
        for first in range(1, 10):
            for second in range(1, 10):
                expected_lines.append(f"{first} * {second} = {first * second}")
            expected_lines.append("----------")
        self.assertEqual(output.splitlines(), expected_lines)
        self.assertEqual(output, self.table_output)

    def test_task_4_analyze_results_output(self):
        self.assertEqual(
            self.results_output,
            "Команды, участвовавшие в чемпионате:\n"
            "* Aston Martin\n"
            "* Ferrari\n"
            "* Mercedes\n"
            "* Williams\n",
        )

    def test_task_4_analyze_results_other_data(self):
        func = self.results_module.analyze_results
        result, output = call_and_capture(
            func,
            [
                {"Zebra": 1, "Alpha": 2},
                {"Alpha": 3, "Zebra": 4},
            ],
        )
        self.assertIsNone(result)
        self.assertEqual(
            output,
            "Команды, участвовавшие в чемпионате:\n* Alpha\n* Zebra\n",
        )

    def test_task_5_demo_output(self):
        self.assertEqual(
            self.winner_output,
            "Команды, участвовавшие в чемпионате:\n"
            "* Aston Martin\n"
            "* Ferrari\n"
            "* Mercedes\n"
            "* Williams\n"
            "В чемпионате победила команда Ferrari с результатом 50 баллов\n",
        )

    def test_task_5_winner_other_data(self):
        func = self.winner_module.analyze_results
        _, output = call_and_capture(
            func,
            [
                {"A": 10, "B": 5},
                {"A": 1, "B": 20},
            ],
        )
        self.assertEqual(
            output,
            "Команды, участвовавшие в чемпионате:\n"
            "* A\n"
            "* B\n"
            "В чемпионате победила команда B с результатом 25 баллов\n",
        )


if __name__ == "__main__":
    unittest.main()
