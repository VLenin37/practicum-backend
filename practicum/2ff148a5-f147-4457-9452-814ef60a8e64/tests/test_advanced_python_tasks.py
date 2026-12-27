import contextlib
import importlib.util
import io
import pathlib
import re
import unittest

PRACTICUM = pathlib.Path(__file__).resolve().parents[2]


def load(rel):
    path = PRACTICUM / rel
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        spec.loader.exec_module(module)
    return module, output.getvalue()


class AdvancedPythonTasksTest(unittest.TestCase):
    def test_generator_task(self):
        _, output = load("c2309346-b3f8-4620-a724-3d6c0d8f5fc7/solution/task_1_squares_generator.py")
        self.assertEqual(output, "126\n")
        source = (PRACTICUM / "c2309346-b3f8-4620-a724-3d6c0d8f5fc7/solution/task_1_squares_generator.py").read_text(encoding="utf-8")
        self.assertIn("(number ** 2 for number in numbers if number % 3 == 0)", source)

    def test_lambda_task_1(self):
        _, output = load("6cf0165b-a741-4ad9-af6b-b85f2a9b2bdb/solution/task_1_greetings.py")
        names = ["Антон", "Соня", "Коля", "Женя", "Тоня", "Стёпа"]
        expected = [f"Привет, {n}!" for n in names] + [f"До завтра, {n}!" for n in names]
        self.assertEqual(output.splitlines(), expected)

    def test_lambda_task_2(self):
        _, output = load("6cf0165b-a741-4ad9-af6b-b85f2a9b2bdb/solution/task_2_greetings_by_letter.py")
        self.assertEqual(
            output.splitlines(),
            [
                "Привет, Антон!",
                "Здравствуй, Соня!",
                "Привет, Коля!",
                "Привет, Женя!",
                "Привет, Тоня!",
                "Здравствуй, Стёпа!",
            ],
        )

    def test_format_float_return_decorator(self):
        module, output = load("5cfd858f-ae35-4aab-95db-b3a4dc214468/solution/task_1_format_float_return.py")
        lines = output.splitlines()
        self.assertEqual(len(lines), 2)
        deco = module.format_float_return

        @deco
        def float_func():
            return 3.14159

        @deco
        def int_func():
            return 5

        @deco
        def str_func():
            return "pi"

        @deco
        def args_func(a, b):
            return a / b

        self.assertEqual(float_func(), 3.14)
        self.assertEqual(int_func(), 5)
        self.assertEqual(str_func(), "pi")
        self.assertEqual(args_func(1, 3), 0.33)
        self.assertTrue(re.fullmatch(r"-?\d+(\.\d{1,2})?", lines[0]) or lines[0] in ("pi", "3.14", "3.1", "3.14159"))

    def test_product(self):
        module, output = load("dbb04a20-c4d4-4a50-8e44-036afc3ce1c2/solution/task_1_product.py")
        self.assertEqual(
            output.splitlines(),
            [
                "Средняя стоимость: 140.0",
                "Прибыль магазина с товара Картошка: 10",
                "Информация о товаре Картошка: название – Картошка, розничная цена – 100, закупочная цена – 90",
            ],
        )
        p = module.Product("Шляпа", 1000, 800)
        self.assertEqual(p.profit, 200)
        self.assertEqual(p.information, "название – Шляпа, розничная цена – 1000, закупочная цена – 800")
        self.assertEqual(module.Product.average_price([100, 300, 800]), 400)
        self.assertEqual(module.Product.average_price(), 0)
        self.assertEqual(module.Product.average_price([]), 0)
        self.assertIsInstance(module.Product.__dict__["average_price"], staticmethod)
        self.assertIsInstance(module.Product.__dict__["profit"], property)

    def test_fibonacci(self):
        module, output = load("2ff148a5-f147-4457-9452-814ef60a8e64/solution/task_1_fibonacci.py")
        self.assertEqual(
            output.splitlines(),
            ["0", "1", "1", "2", "3", "5", "8", "13", "21", "34"],
        )
        self.assertEqual(list(module.fibonacci(6)), [0, 1, 1, 2, 3, 5])
        self.assertEqual(list(module.fibonacci(1)), [0])
        self.assertEqual(list(module.fibonacci(0)), [])

    def test_obfuscator(self):
        module, output = load("2ff148a5-f147-4457-9452-814ef60a8e64/solution/task_2_obfuscator.py")
        self.assertEqual(
            output.strip(),
            "{'name': 'S*******v', 'password': '**********'}",
        )
        deco = module.obfuscator

        @deco
        def creds():
            return {"name": "Vasya", "password": "123456"}

        self.assertEqual(creds(), {"name": "V***a", "password": "******"})

        @deco
        def short():
            return {"name": "Al", "password": "x"}

        self.assertEqual(short(), {"name": "Al", "password": "*"})

    def test_user(self):
        module, output = load("2ff148a5-f147-4457-9452-814ef60a8e64/solution/task_3_user.py")
        self.assertEqual(output, "Стас Басов\n")
        user = module.User.with_name("Стас", "Басов")
        self.assertEqual(user.full_name, "Стас Басов")
        nick = module.User.with_username("nestas_anonymous")
        self.assertEqual(nick.full_name, "@nestas_anonymous")
        self.assertIsNone(nick.first_name)
        self.assertIsNone(nick.last_name)
        self.assertEqual(nick.username, "nestas_anonymous")
        self.assertTrue(module.User.is_username_allowed("nestas"))
        self.assertFalse(module.User.is_username_allowed("admin"))
        self.assertFalse(module.User.is_username_allowed("admin_nestas_anonymous"))
        with self.assertRaises(ValueError) as ctx:
            module.User.with_username("admin_nestas_anonymous")
        self.assertEqual(str(ctx.exception), "Некорректное имя пользователя")
        with self.assertRaises(ValueError) as ctx:
            module.User()
        self.assertEqual(str(ctx.exception), "Необходимо указать параметры пользователя")


if __name__ == "__main__":
    unittest.main()
