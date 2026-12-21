import contextlib
import importlib.util
import inspect
import io
import pathlib
import unittest

SOLUTION = (
    pathlib.Path(__file__).resolve().parents[1]
    / "solution"
    / "task_2_watering.py"
)


def load_solution():
    spec = importlib.util.spec_from_file_location("task_2_watering", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        spec.loader.exec_module(module)
    return module, buffer.getvalue()


class WateringFunctionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.demo_output = load_solution()

    def call_and_capture(self, *args, **kwargs):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            result = self.module.calculate_watering(*args, **kwargs)
        return result, buffer.getvalue()

    def test_signature_and_default_value(self):
        signature = inspect.signature(self.module.calculate_watering)
        self.assertEqual(
            list(signature.parameters),
            ["plant_type", "number_of_plants", "volume_per_plant"],
        )
        self.assertEqual(signature.parameters["volume_per_plant"].default, 2.5)

    def test_positional_arguments(self):
        result, output = self.call_and_capture("Огурцы", 20, 3)
        self.assertIsNone(result)
        self.assertEqual(
            output,
            "Огурцы 20 шт.: для полива требуется 60 л воды.\n",
        )

    def test_default_volume(self):
        result, output = self.call_and_capture("Кивано", 15)
        self.assertIsNone(result)
        self.assertEqual(
            output,
            "Кивано 15 шт.: для полива требуется 37.5 л воды.\n",
        )

    def test_named_arguments(self):
        result, output = self.call_and_capture(
            number_of_plants=15, plant_type="Тыквы"
        )
        self.assertIsNone(result)
        self.assertEqual(
            output,
            "Тыквы 15 шт.: для полива требуется 37.5 л воды.\n",
        )

    def test_named_arguments_with_explicit_volume(self):
        result, output = self.call_and_capture(
            plant_type="Помидоры",
            number_of_plants=10,
            volume_per_plant=1.5,
        )
        self.assertIsNone(result)
        self.assertEqual(
            output,
            "Помидоры 10 шт.: для полива требуется 15.0 л воды.\n",
        )

    def test_demo_output(self):
        self.assertEqual(
            self.demo_output,
            "Артишоки 20 шт.: для полива требуется 80 л воды.\n"
            "Кивано 15 шт.: для полива требуется 37.5 л воды.\n"
            "Тыквы 15 шт.: для полива требуется 37.5 л воды.\n",
        )


if __name__ == "__main__":
    unittest.main()
