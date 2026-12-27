import contextlib
import importlib.util
import io
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        spec.loader.exec_module(module)
    return module, output.getvalue()


class ClassesTasksTest(unittest.TestCase):
    def test_task_1_employee_stub(self):
        module, _ = load(
            ROOT / "7768c637-6363-4c96-ae57-0ea135d8d9ec" / "solution" / "task_1_employee_stub.py"
        )
        self.assertTrue(isinstance(module.Employee, type))
        self.assertIsInstance(module.manager, module.Employee)
        self.assertIsInstance(module.developer, module.Employee)
        self.assertIsInstance(module.manager, object)
        self.assertNotEqual(id(module.manager), id(module.developer))

    def test_task_2_employee_attributes(self):
        module, output = load(
            ROOT / "b59d84ca-4782-4809-b933-79b08e5200cf" / "solution" / "task_2_employee_attributes.py"
        )
        self.assertEqual(module.Employee.vacation_days, 28)
        self.assertEqual(
            output.splitlines(),
            [
                "Имя: Роберт, Фамилия: Крузо, Пол: м, Отпускных дней в году: 28.",
                "Имя: Анна, Фамилия: Каренина, Пол: ж, Отпускных дней в году: 28.",
            ],
        )
        employee = module.Employee("Иван", "Иванов", "м")
        self.assertEqual(employee.first_name, "Иван")
        self.assertEqual(employee.second_name, "Иванов")
        self.assertEqual(employee.gender, "м")
        self.assertEqual(employee.vacation_days, 28)

    def test_task_3_employee_vacation(self):
        module, output = load(
            ROOT / "52ecabc1-16c3-4169-81dd-b1700b97297d" / "solution" / "task_3_employee_vacation.py"
        )
        self.assertEqual(output, "Остаток отпускных дней: 21.\n")
        employee = module.Employee("Иван", "Иванов", "м")
        self.assertEqual(employee.remaining_vacation_days, 28)
        employee.consume_vacation(5)
        self.assertEqual(employee.remaining_vacation_days, 23)
        self.assertEqual(employee.get_vacation_details(), "Остаток отпускных дней: 23.")
        other = module.Employee("Пётр", "Петров", "м")
        self.assertEqual(other.remaining_vacation_days, 28)
        self.assertEqual(employee.__class__.vacation_days, 28)

    def test_task_4_bacteria_producer(self):
        module, output = load(
            ROOT / "fdd304ab-93f5-4bde-b418-3983455ad944" / "solution" / "task_4_bacteria_producer.py"
        )
        self.assertEqual(
            output.splitlines(),
            [
                "В популяции нет бактерий, удалять нечего",
                "Добавлена одна бактерия. Бактерий в колонии: 1",
                "Добавлена одна бактерия. Бактерий в колонии: 2",
                "Добавлена одна бактерия. Бактерий в колонии: 3",
                "Нет места под новую бактерию",
                "Одна бактерия удалена. Бактерий в колонии: 2",
            ],
        )
        producer = module.BacteriaProducer(2)
        self.assertEqual(producer.max_bacteria, 2)
        self.assertEqual(producer.current_bacteria_count, 0)
        p = module.BacteriaProducer(1)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            p.create()
            p.create()
            p.delete()
            p.delete()
        self.assertEqual(
            buf.getvalue().splitlines(),
            [
                "Добавлена одна бактерия. Бактерий в колонии: 1",
                "Нет места под новую бактерию",
                "Одна бактерия удалена. Бактерий в колонии: 0",
                "В популяции нет бактерий, удалять нечего",
            ],
        )
        self.assertEqual(p.current_bacteria_count, 0)

    def test_task_5_mushrooms_collector(self):
        module, output = load(
            ROOT / "fdd304ab-93f5-4bde-b418-3983455ad944" / "solution" / "task_5_mushrooms_collector.py"
        )
        self.assertEqual(
            output.splitlines(),
            [
                "Нельзя добавить ядовитый гриб",
                "Подосиновик, Белый",
                "Подосиновик, Белый",
                "Лисичка",
            ],
        )
        a = module.MushroomsCollector()
        b = module.MushroomsCollector()
        self.assertEqual(str(a), "")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            a.add_mushroom("Мухомор")
            a.add_mushroom("Поганка")
            a.add_mushroom("Белый")
            b.add_mushroom("Рыжик")
            b.add_mushroom("Груздь")
        self.assertIn("Нельзя добавить ядовитый гриб", buf.getvalue())
        self.assertEqual(a.mushrooms, ["Белый"])
        self.assertEqual(b.mushrooms, ["Рыжик", "Груздь"])
        self.assertIsNot(a.mushrooms, b.mushrooms)
        self.assertEqual(str(b), "Рыжик, Груздь")
        self.assertTrue(a.is_poisonous("Мухомор"))
        self.assertTrue(a.is_poisonous("Поганка"))
        self.assertFalse(a.is_poisonous("Лисичка"))


if __name__ == "__main__":
    unittest.main()
