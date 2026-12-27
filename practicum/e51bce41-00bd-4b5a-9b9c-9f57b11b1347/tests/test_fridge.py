import datetime as dt
import importlib.util
import pathlib
import unittest
from decimal import Decimal

SOLUTION_DIR = pathlib.Path(__file__).resolve().parents[1] / "solution"


def load_fridge():
    path = SOLUTION_DIR / "fridge.py"
    spec = importlib.util.spec_from_file_location("fridge", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FridgeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fridge = load_fridge()

    def make_empty_goods(self):
        return {}

    def test_add_new_and_existing_product(self):
        goods = self.make_empty_goods()
        result = self.fridge.add(goods, "Яйца", Decimal("10"), "2023-9-30")
        self.assertIsNone(result)
        self.assertEqual(
            goods,
            {
                "Яйца": [
                    {
                        "amount": Decimal("10"),
                        "expiration_date": dt.date(2023, 9, 30),
                    }
                ]
            },
        )
        self.fridge.add(goods, "Яйца", Decimal("3"), "2023-10-15")
        self.assertEqual(len(goods["Яйца"]), 2)
        self.assertEqual(
            goods["Яйца"][1],
            {
                "amount": Decimal("3"),
                "expiration_date": dt.date(2023, 10, 15),
            },
        )

    def test_add_without_expiration_date(self):
        goods = self.make_empty_goods()
        self.fridge.add(goods, "Вода", Decimal("2.5"))
        self.assertEqual(
            goods,
            {
                "Вода": [
                    {"amount": Decimal("2.5"), "expiration_date": None}
                ]
            },
        )

    def test_add_multiword_title(self):
        goods = self.make_empty_goods()
        self.fridge.add(goods, "Пельмени Универсальные", Decimal("2"), "2023-10-28")
        self.assertEqual(
            goods["Пельмени Универсальные"],
            [
                {
                    "amount": Decimal("2"),
                    "expiration_date": dt.date(2023, 10, 28),
                }
            ],
        )

    def test_add_by_note_with_date(self):
        goods = self.make_empty_goods()
        result = self.fridge.add_by_note(goods, "Яйца гусиные 4 2023-07-15")
        self.assertIsNone(result)
        self.assertEqual(
            goods,
            {
                "Яйца гусиные": [
                    {
                        "amount": Decimal("4"),
                        "expiration_date": dt.date(2023, 7, 15),
                    }
                ]
            },
        )

    def test_add_by_note_without_date_and_decimal_amount(self):
        goods = self.make_empty_goods()
        self.fridge.add_by_note(goods, "Молоко 1.5")
        self.fridge.add_by_note(goods, "Молоко 2.25 2024-01-01")
        self.assertEqual(
            goods,
            {
                "Молоко": [
                    {
                        "amount": Decimal("1.5"),
                        "expiration_date": None,
                    },
                    {
                        "amount": Decimal("2.25"),
                        "expiration_date": dt.date(2024, 1, 1),
                    },
                ]
            },
        )

    def test_add_by_note_with_single_word_title(self):
        goods = self.make_empty_goods()
        self.fridge.add_by_note(goods, "Яйца 10")
        self.assertEqual(
            goods,
            {"Яйца": [{"amount": Decimal("10"), "expiration_date": None}]},
        )

    def test_find_is_case_insensitive(self):
        goods = {
            "Яйца": [],
            "Яйца гусиные": [],
            "Морковь": [],
        }
        self.assertEqual(
            self.fridge.find(goods, "Яйц"),
            ["Яйца", "Яйца гусиные"],
        )
        self.assertEqual(self.fridge.find(goods, "яйца"), ["Яйца", "Яйца гусиные"])
        self.assertEqual(self.fridge.find(goods, "морк"), ["Морковь"])
        self.assertEqual(self.fridge.find(goods, "нет такого"), [])

    def test_get_amount_sums_batches_and_matches_substring(self):
        goods = {
            "Яйца": [{"amount": Decimal("1"), "expiration_date": None}],
            "Морковь": [
                {"amount": Decimal("2"), "expiration_date": None},
                {"amount": Decimal("3"), "expiration_date": None},
            ],
            "Вода": [{"amount": Decimal("2.5"), "expiration_date": None}],
        }
        self.assertEqual(self.fridge.get_amount(goods, "яйца"), Decimal("1"))
        self.assertEqual(self.fridge.get_amount(goods, "морковь"), Decimal("5"))
        self.assertEqual(self.fridge.get_amount(goods, "ВО"), Decimal("2.5"))
        self.assertEqual(self.fridge.get_amount(goods, "нет"), Decimal("0"))
        self.assertIsInstance(self.fridge.get_amount(goods, "яйца"), Decimal)

    def test_get_expired_boundaries_and_amounts(self):
        today = dt.date.today()
        goods = {
            "Хлеб": [
                {"amount": Decimal("1"), "expiration_date": None},
                {
                    "amount": Decimal("1"),
                    "expiration_date": today - dt.timedelta(days=10),
                },
            ],
            "Яйца": [
                {
                    "amount": Decimal("2"),
                    "expiration_date": today + dt.timedelta(days=2),
                },
                {
                    "amount": Decimal("3"),
                    "expiration_date": today + dt.timedelta(days=1),
                },
            ],
            "Вода": [{"amount": Decimal("100"), "expiration_date": None}],
            "Молоко": [
                {
                    "amount": Decimal("5"),
                    "expiration_date": today + dt.timedelta(days=3),
                }
            ],
        }
        self.assertEqual(
            self.fridge.get_expired(goods),
            [("Хлеб", Decimal("1"))],
        )
        self.assertEqual(
            self.fridge.get_expired(goods, 1),
            [("Хлеб", Decimal("1")), ("Яйца", Decimal("3"))],
        )
        self.assertEqual(
            self.fridge.get_expired(goods, 2),
            [("Хлеб", Decimal("1")), ("Яйца", Decimal("5"))],
        )
        self.assertEqual(
            self.fridge.get_expired(goods, 3),
            [
                ("Хлеб", Decimal("1")),
                ("Яйца", Decimal("5")),
                ("Молоко", Decimal("5")),
            ],
        )
        for title, amount in self.fridge.get_expired(goods, 2):
            self.assertIsInstance(title, str)
            self.assertIsInstance(amount, Decimal)

    def test_get_expired_includes_today(self):
        today = dt.date.today()
        goods = {
            "Сегодня": [
                {
                    "amount": Decimal("2"),
                    "expiration_date": today,
                }
            ],
            "Завтра": [
                {
                    "amount": Decimal("3"),
                    "expiration_date": today + dt.timedelta(days=1),
                }
            ],
        }
        self.assertEqual(
            self.fridge.get_expired(goods),
            [("Сегодня", Decimal("2"))],
        )

    def test_get_expired_merges_batches_of_same_product(self):
        today = dt.date.today()
        goods = {
            "Пельмени": [
                {
                    "amount": Decimal("0.5"),
                    "expiration_date": today - dt.timedelta(days=1),
                },
                {
                    "amount": Decimal("2"),
                    "expiration_date": today,
                },
                {
                    "amount": Decimal("5"),
                    "expiration_date": today + dt.timedelta(days=5),
                },
            ]
        }
        self.assertEqual(
            self.fridge.get_expired(goods),
            [("Пельмени", Decimal("2.5"))],
        )
        self.assertEqual(
            self.fridge.get_expired(goods, -1),
            [("Пельмени", Decimal("0.5"))],
        )
        self.assertEqual(
            self.fridge.get_expired(goods, -10),
            [],
        )


if __name__ == "__main__":
    unittest.main()
