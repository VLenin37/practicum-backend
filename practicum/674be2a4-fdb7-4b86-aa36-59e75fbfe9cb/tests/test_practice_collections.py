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


class PracticeCollectionsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.winners_module, cls.winners_output = load_module("task_1_check_winners.py")
        cls.stickers_module, cls.stickers_output = load_module("task_2_stickers_comparison.py")
        cls.palindrome_module, cls.palindrome_output = load_module("task_3_is_palindrome.py")
        cls.selection_module, cls.selection_output = load_module("task_4_get_selection.py")

    def test_task_1_demo_output(self):
        self.assertEqual(
            self.winners_output,
            "Вы в тройке победителей!\n"
            "Вы не попали в тройку победителей.\n"
            "Вы не попали в тройку победителей.\n",
        )

    def test_task_1_check_winners_prints_only(self):
        func = self.winners_module.check_winners
        result, output = call_and_capture(func, [10, 20, 30, 40], 30)
        self.assertIsNone(result)
        self.assertEqual(output, "Вы в тройке победителей!\n")
        result, output = call_and_capture(func, [10, 20, 30, 40], 20)
        self.assertIsNone(result)
        self.assertEqual(output, "Вы в тройке победителей!\n")
        result, output = call_and_capture(func, [10, 20, 30, 40], 10)
        self.assertIsNone(result)
        self.assertEqual(output, "Вы не попали в тройку победителей.\n")
        result, output = call_and_capture(func, [5, 1, 4, 3, 2], 3)
        self.assertEqual(output, "Вы в тройке победителей!\n")

    def test_task_2_demo_output(self):
        self.assertEqual(
            self.stickers_output,
            "Стикеры, которые есть только у Стаса: ['Ада Лавлейс', 'Маргарет Гамильтон']\n"
            "Стикеры, которые есть только у Антона: ['Гвидо ван Россум', 'Деннис Ричи', 'Кен Томпсон']\n"
            "Стикеры, которые есть и у Стаса, и у Антона: ['Бьярн Страуструп', 'Линус Торвальдс', 'Тим Бернерс-Ли']\n",
        )

    def test_task_2_example_from_description(self):
        result = self.stickers_module.get_stickers_comparison(
            ["камень", "ножницы", "бумага", "карандаш"],
            ["карандаш", "огонь", "вода", "огонь"],
        )
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 3)
        self.assertEqual(
            result,
            (["бумага", "камень", "ножницы"], ["вода", "огонь"], ["карандаш"]),
        )
        for part in result:
            self.assertIsInstance(part, list)
            self.assertEqual(part, sorted(set(part)))

    def test_task_3_demo_output(self):
        self.assertEqual(self.palindrome_output, "True\nFalse\n")

    def test_task_3_is_palindrome_cases(self):
        func = self.palindrome_module.is_palindrome
        self.assertIs(func("А роза упала на лапу Азора"), True)
        self.assertIs(func("Не палиндром"), False)
        self.assertIs(func("111 11 111 1"), True)
        self.assertIs(func("Ушами машу"), True)
        self.assertIs(func("Тонет енот"), True)
        self.assertIs(func("Ужа сопливого в ил посажу"), True)
        self.assertIs(func(""), True)
        self.assertIs(func("abc cba"), True)
        self.assertIs(func("abc"), False)

    def test_task_4_demo_output(self):
        self.assertEqual(
            self.selection_output,
            "Выборка: [150.3, 155, 160.4, 162.7, 163, 168.9, 170, 179.1]\n",
        )

    def test_task_4_get_selection_cases(self):
        func = self.selection_module.get_selection
        self.assertEqual(func([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), [2, 3, 4, 5, 6, 7, 8, 9])
        self.assertEqual(func(list(range(20))), list(range(2, 18)))
        self.assertEqual(func([1, 2, 3]), [1, 2, 3])
        self.assertEqual(func([]), [])
        source = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = func(source)
        self.assertEqual(source, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        self.assertIsNot(result, source)


if __name__ == "__main__":
    unittest.main()
