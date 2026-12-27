import contextlib
import importlib.util
import io
import pathlib
import unittest
from decimal import Decimal

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def load_solution():
    path = SOLUTION_DIR / "task_1_ellipse_area.py"
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        spec.loader.exec_module(module)
    return module, output.getvalue()


class EllipseAreaTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.output = load_solution()

    def test_output_matches_template(self):
        self.assertEqual(
            self.output,
            "Площадь пруда: 13.74446786 кв.м.\n"
            "Количество воды для наполнения пруда: 4.810563751 куб.м.\n",
        )

    def test_area_is_decimal_and_uses_precision(self):
        area = self.module.get_ellipse_area(
            self.module.long_axis, self.module.short_axis
        )
        self.assertIsInstance(area, Decimal)
        self.assertEqual(area, Decimal("13.74446786"))
        self.assertEqual(self.module.area, area)

    def test_area_accepts_decimal_arguments(self):
        self.assertIsInstance(self.module.long_axis, Decimal)
        self.assertIsInstance(self.module.short_axis, Decimal)
        self.assertIsInstance(self.module.depth, Decimal)
        self.assertEqual(self.module.volume, Decimal("4.810563751"))

    def test_precision_is_ten(self):
        from decimal import getcontext

        self.assertEqual(getcontext().prec, 10)


if __name__ == "__main__":
    unittest.main()
