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


class SequencesTasksTest(unittest.TestCase):
    def test_task_1_phrase(self):
        _, output = load_module("task_1_phrase_slices.py")
        self.assertEqual(output, "ты программист\n")

    def test_task_2_compare_sequences_demo(self):
        _, output = load_module("task_2_compare_sequences.py")
        self.assertEqual(
            output,
            "Список [69, 59, 57, 60, 63, 44, 46, 69] больше.\n",
        )

    def test_task_2_compare_sequences_cases(self):
        module, _ = load_module("task_2_compare_sequences.py")
        func = module.compare_sequences
        self.assertEqual(func([1, 2], [1, 2]), "Списки равны.")
        self.assertEqual(func([1, 2, 3], [1, 2]), "Список [1, 2, 3] больше.")
        self.assertEqual(func([1, 2], [1, 2, 3]), "Список [1, 2, 3] больше.")
        self.assertEqual(func([3], [1, 2]), "Список [3] больше.")
        self.assertEqual(func([15, 2, "11"], [15, 2, "101"]), "Список [15, 2, '11'] больше.")


if __name__ == "__main__":
    unittest.main()
