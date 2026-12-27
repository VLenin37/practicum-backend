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


class ListsTasksTest(unittest.TestCase):
    def test_task_1_movie_list(self):
        module, output = load_module("task_1_movie_list.py")
        self.assertIsInstance(module.movie_name_sequence, list)
        self.assertEqual(module.movie_name_sequence, list("Джонни Мнемоник"))
        self.assertEqual(
            output,
            "['Д', 'ж', 'о', 'н', 'н', 'и', ' ', 'М', 'н', 'е', 'м', 'о', 'н', 'и', 'к']\n",
        )

    def test_task_2_word_from_indices(self):
        _, output = load_module("task_2_word_from_indices.py")
        self.assertEqual(output, "Д\nо\nм\nи\nк\n")

    def test_task_3_unpack_apples(self):
        module, output = load_module("task_3_unpack_apples.py")
        self.assertEqual(output, "61 69\n")
        self.assertEqual(module.monday, 61)
        self.assertEqual(module.tuesday, 58)
        self.assertEqual(module.wednesday, 56)
        self.assertEqual(module.thursday, 34)
        self.assertEqual(module.friday, 67)
        self.assertEqual(module.saturday, 50)
        self.assertEqual(module.sunday, 74)
        self.assertEqual(module.next_monday, 64)
        self.assertEqual(module.next_tuesday, 78)
        self.assertEqual(module.next_wednesday, 69)


if __name__ == "__main__":
    unittest.main()
