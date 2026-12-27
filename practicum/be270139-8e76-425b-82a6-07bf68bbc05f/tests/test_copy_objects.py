import contextlib
import importlib.util
import io
import pathlib
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


class CopyObjectsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = SOLUTION_DIR / "task_1_copy_objects.py"
        spec = importlib.util.spec_from_file_location(path.stem, path)
        cls.module = importlib.util.module_from_spec(spec)
        cls.output = io.StringIO()
        with contextlib.redirect_stdout(cls.output):
            spec.loader.exec_module(cls.module)

    def test_output(self):
        self.assertEqual(self.output.getvalue(), "Max\nAlex\n")

    def test_shallow_and_deep_copy_difference(self):
        module = self.module
        self.assertEqual(module.data_copy[0]["name"], "Max")
        self.assertEqual(module.data_deep[0]["name"], "Alex")
        self.assertIs(module.data[0], module.data_copy[0])
        self.assertIsNot(module.data[0], module.data_deep[0])


if __name__ == "__main__":
    unittest.main()
