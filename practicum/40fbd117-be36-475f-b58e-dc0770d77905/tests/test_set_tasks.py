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


class SetTasksTest(unittest.TestCase):
    def test_task_1_unique_chars(self):
        module, output = load_module("task_1_unique_chars_count.py")
        self.assertEqual(output, "33\n")
        self.assertIsInstance(module.uniq_chars, set)
        self.assertNotIn(" ", module.uniq_chars)
        self.assertEqual(module.uniq_chars_count, 33)

    def test_task_2_common_words_demo(self):
        module, output = load_module("task_2_common_words_count.py")
        self.assertEqual(
            output, "Общих уникальных слов в предложениях: 3\n"
        )
        self.assertEqual(module.common_words_count, 3)

    def test_task_2_common_words_examples(self):
        module, _ = load_module("task_2_common_words_count.py")
        func = module.find_common_words_count
        self.assertEqual(
            func("наш кот ест суп", "тёк под пол наш суп это всё наш кот"),
            3,
        )
        self.assertEqual(func("a b c", "d e f"), 0)
        self.assertEqual(func("a a a", "a b"), 1)
        self.assertEqual(func("", "a b"), 0)

    def test_task_3_garden_sets(self):
        module, output = load_module("task_3_garden_sets.py")
        self.assertEqual(module.common_vegetables, {"помидоры"})
        self.assertEqual(module.only_first_garden, {"огурцы", "морковь"})
        self.assertEqual(module.only_second_garden, {"перец", "лук"})
        lines = output.strip().splitlines()
        self.assertEqual(len(lines), 3)
        self.assertTrue(
            lines[0].startswith("Овощи, растущие и в первом, и во втором огороде: ")
        )
        self.assertTrue(
            lines[1].startswith("Овощи, растущие только в первом огороде: ")
        )
        self.assertTrue(
            lines[2].startswith("Овощи, растущие только во втором огороде: ")
        )
        self.assertEqual(eval(lines[0].split(": ", 1)[1]), {"помидоры"})
        self.assertEqual(eval(lines[1].split(": ", 1)[1]), {"морковь", "огурцы"})
        self.assertEqual(eval(lines[2].split(": ", 1)[1]), {"лук", "перец"})


if __name__ == "__main__":
    unittest.main()
