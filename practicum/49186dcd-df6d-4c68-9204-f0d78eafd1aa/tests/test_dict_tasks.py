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


class DictTasksTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.output = load_module("task_1_create_vegetable_info.py")

    def test_demo_output(self):
        self.assertEqual(
            self.output,
            "{'Помидоры': ('Красный куб', 6.5), 'Огурцы': ('Аллигатор', 4.3), "
            "'Баклажаны': ('Василёк', 2.8), 'Перец': ('Тропический закат', 2.2), "
            "'Капуста': ('Арктик', 3.5)}\n",
        )

    def test_example_from_description(self):
        result = self.module.create_vegetable_info(
            ["Ананасы", "Тыквы", "Картофель"],
            ["Броненосец", "Big Orange", "White Digger"],
            [3.1, 4.8, 3.3],
        )
        self.assertEqual(
            result,
            {
                "Ананасы": ("Броненосец", 3.1),
                "Тыквы": ("Big Orange", 4.8),
                "Картофель": ("White Digger", 3.3),
            },
        )

    def test_returns_dict_with_tuples(self):
        result = self.module.create_vegetable_info(
            ["А", "Б"], ["сорт1", "сорт2"], [1.5, 2.5]
        )
        self.assertIsInstance(result, dict)
        self.assertEqual(result, {"А": ("сорт1", 1.5), "Б": ("сорт2", 2.5)})

    def test_source_uses_two_zip_calls(self):
        source = (SOLUTION_DIR / "task_1_create_vegetable_info.py").read_text(
            encoding="utf-8"
        )
        self.assertGreaterEqual(source.count("zip("), 2)


if __name__ == "__main__":
    unittest.main()
