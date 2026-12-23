import contextlib
import io
import pathlib
import unittest

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"
SOURCE = (SOLUTION_DIR / "task_1_quadrant.py").read_text(encoding="utf-8")


def output_for(x, y):
    code = SOURCE.replace("x = -2\ny = 5\n", f"x = {x}\ny = {y}\n", 1)
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        exec(compile(code, "task_1_quadrant.py", "exec"), {})
    return buffer.getvalue().strip()


class QuadrantTest(unittest.TestCase):
    def test_default_output(self):
        self.assertEqual(output_for(-2, 5), "Вторая четверть")
        self.assertEqual(output_for(-2, 5), output_for(-2, 5))

    def test_all_quadrants_and_axes(self):
        cases = [
            (-2, 5, "Вторая четверть"),
            (2, 5, "Первая четверть"),
            (2, -5, "Четвертая четверть"),
            (-2, -5, "Третья четверть"),
            (0, 2, "Точка лежит на оси координат и не принадлежит ни одной четверти"),
            (2, 0, "Точка лежит на оси координат и не принадлежит ни одной четверти"),
            (0, 0, "Точка лежит на оси координат и не принадлежит ни одной четверти"),
        ]
        for x, y, expected in cases:
            with self.subTest(x=x, y=y):
                self.assertEqual(output_for(x, y), expected)


if __name__ == "__main__":
    unittest.main()
