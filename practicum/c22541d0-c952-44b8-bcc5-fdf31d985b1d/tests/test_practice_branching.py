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
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(module)
    return module


class PracticeBranchingTest(unittest.TestCase):
    def test_count_tiles(self):
        module = load_module("task_1_count_tiles.py")
        self.assertEqual(module.count_tiles(2, 2), 20)
        self.assertEqual(module.count_tiles(1, 2, 3), 16)
        self.assertEqual(module.count_tiles(2, 5, 3), 47)
        self.assertEqual(module.count_tiles(3, 4), 2 * 4 * 3 + 2 * 4 * 3 + 4 * 4)

    def test_count_tiles_default_width_equals_length(self):
        module = load_module("task_1_count_tiles.py")
        self.assertEqual(module.count_tiles(2, 5), module.count_tiles(2, 5, 5))

    def test_check_pool_capacity_basic(self):
        module = load_module("task_2_check_pool_capacity.py")
        self.assertIs(module.check_pool_capacity(4, 2), True)
        self.assertIs(module.check_pool_capacity(8, 2), True)
        self.assertIs(module.check_pool_capacity(9, 2), False)
        self.assertIs(module.check_pool_capacity(25, 5, 2), False)
        self.assertIs(module.check_pool_capacity(20, 5, 2), True)

    def test_check_pool_capacity_negatives_and_zero_area(self):
        module = load_module("task_2_check_pool_capacity.py")
        self.assertIs(module.check_pool_capacity(-4, -2), True)
        self.assertIs(module.check_pool_capacity(25, -5, -2), False)
        self.assertIs(module.check_pool_capacity(1, 0), False)
        self.assertIs(module.check_pool_capacity(1, 5, 0), False)
        self.assertIs(module.check_pool_capacity(0, 0, 0), False)


if __name__ == "__main__":
    unittest.main()
