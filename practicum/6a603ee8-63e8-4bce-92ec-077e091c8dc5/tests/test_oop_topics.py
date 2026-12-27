import contextlib
import datetime
import importlib.util
import io
import pathlib
import unittest

PRACTICUM = pathlib.Path(__file__).resolve().parents[2]
INHERITANCE = PRACTICUM / "8a925774-5766-49ea-ab63-67ace050377f" / "solution" / "task_1_employees_inheritance.py"
INCapsulation = PRACTICUM / "2180ff2b-0457-4e14-8c0c-4a858cb312b0" / "solution" / "task_2_office_employee.py"
PRODUCTS = PRACTICUM / "6a603ee8-63e8-4bce-92ec-077e091c8dc5" / "solution" / "product_classes.py"
STORES = PRACTICUM / "6a603ee8-63e8-4bce-92ec-077e091c8dc5" / "solution" / "store_classes.py"
CUSTOMER = PRACTICUM / "6a603ee8-63e8-4bce-92ec-077e091c8dc5" / "solution" / "customer_discount.py"


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        spec.loader.exec_module(module)
    return module, output.getvalue()


class OopTopicsTest(unittest.TestCase):
    def test_inheritance(self):
        m, out = load(INHERITANCE)
        self.assertTrue(issubclass(m.FullTimeEmployee, m.Employee))
        self.assertTrue(issubclass(m.PartTimeEmployee, m.Employee))
        ft = m.FullTimeEmployee("Роберт", "Крузо", "м")
        pt = m.PartTimeEmployee("Алёна", "Пятницкая", "ж")
        self.assertEqual(ft.remaining_vacation_days, 28)
        self.assertEqual(pt.remaining_vacation_days, 14)
        self.assertEqual(
            ft.get_unpaid_vacation("2023-07-01", 5),
            "Начало неоплачиваемого отпуска: 2023-07-01, продолжительность: 5 дней.",
        )
        pt.consume_vacation(4)
        self.assertEqual(pt.remaining_vacation_days, 10)
        self.assertEqual(pt.get_vacation_details(), "Остаток отпускных дней: 10.")
        self.assertEqual(
            out.splitlines(),
            [
                "Начало неоплачиваемого отпуска: 2023-07-01, продолжительность: 5 дней.",
                "Остаток отпускных дней: 14.",
            ],
        )

    def test_incapsulation(self):
        m, out = load(INCapsulation)
        self.assertEqual(
            out.splitlines(),
            [
                "У сотрудника осталось 22 дн. отпуска.",
                "За 10 дн. отпуска сотрудник получит 7500 руб.",
            ],
        )
        emp = m.OfficeEmployee("Иван", "Иванов", "м", 1, 60000)
        self.assertEqual(emp.worker_class, 1)
        self.assertEqual(emp.remaining_vacation_days, 30)
        self.assertEqual(emp.get_vacation_payment(15), 15000)
        self.assertEqual(emp.get_vacation_payment(1), 1000)
        self.assertTrue(hasattr(emp, "_employee_id"))
        self.assertIsInstance(emp._employee_id, int)
        base = m.Employee("Иван", "Иванов", "м")
        self.assertFalse(hasattr(base, "__salary"))
        self.assertFalse(hasattr(emp, "__salary"))
        emp.consume_vacation(5)
        self.assertEqual(emp.get_remaining_vacation_days(), 25)

    def test_products(self):
        m, out = load(PRODUCTS)
        self.assertEqual(m.Product("Сковорода", 42).get_basic_info(), "Сковорода (в наличии: 42)")
        self.assertIsNone(m.Product("Сковорода", 42).get_full_info())
        self.assertEqual(
            m.Kettlebell("Гиря детская", 12, 0.75).get_full_info(),
            "Гиря детская (в наличии: 12). Вес: 0.75 кг",
        )
        self.assertEqual(
            m.Clothing("Шляпа с рукавами", 3, "XXL").get_full_info(),
            "Шляпа с рукавами (в наличии: 3). Размер: XXL",
        )
        self.assertEqual(
            out.splitlines(),
            [
                "Гиря малая (в наличии: 15). Вес: 2 кг",
                "Футболка (в наличии: 5). Размер: L",
            ],
        )
        self.assertTrue(issubclass(m.Kettlebell, m.Product))
        self.assertTrue(issubclass(m.Clothing, m.Product))

    def test_stores(self):
        m, out = load(STORES)
        self.assertEqual(
            out.splitlines(),
            [
                "Магазин по адресу Улица Немига, 57 29.03.2024 работает",
                "Магазин по адресу Улица Немига, 57 30.03.2024 не работает",
                "Магазин по адресу Улица Толе би, 321 29.03.2024 не работает",
                "Магазин по адресу Улица Толе би, 321 30.03.2024 работает",
                "Магазин по адресу Улица Арбат, 60 29.03.2024 работает",
                "Магазин по адресу Улица Арбат, 60 30.03.2024 работает",
            ],
        )
        sat = datetime.datetime(2024, 3, 30)
        fri = datetime.datetime(2024, 3, 29)
        sun = datetime.datetime(2024, 3, 31)
        mini = m.MiniStore("A")
        weekend = m.WeekendStore("B")
        nonstop = m.NonStopStore("C")
        self.assertFalse(mini.is_open(sat))
        self.assertTrue(mini.is_open(fri))
        self.assertTrue(weekend.is_open(sat))
        self.assertTrue(weekend.is_open(sun))
        self.assertFalse(weekend.is_open(fri))
        self.assertTrue(nonstop.is_open(sat))
        self.assertTrue(nonstop.is_open(fri))
        self.assertEqual(
            mini.get_info("29.03.2024"),
            "Магазин по адресу A 29.03.2024 работает",
        )

    def test_customer(self):
        m, out = load(CUSTOMER)
        self.assertEqual(
            out.splitlines(),
            [
                "С исходной скидкой Иван Иванович заплатит 76.5 рублей вместо 85",
                "С новой скидкой Иван Иванович заплатит 17.0 рублей вместо 85",
            ],
        )
        c = m.Customer("Тест")
        self.assertEqual(c.name, "Тест")
        self.assertEqual(c.get_price(100), 90.0)
        self.assertEqual(c.get_price(85), 76.5)
        self.assertFalse(hasattr(c, "__discount"))
        self.assertTrue(hasattr(c, "_Customer__discount"))
        result = c.set_discount(50)
        self.assertIsNone(result)
        self.assertEqual(c.get_price(200), 100.0)
        c.set_discount(80)
        self.assertEqual(c.get_price(200), 40.0)
        c.set_discount(90)
        self.assertEqual(c.get_price(200), 40.0)
        c.set_discount(0)
        self.assertEqual(c.get_price(200), 200.0)


if __name__ == "__main__":
    unittest.main()
