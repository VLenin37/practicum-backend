# Урок «Практика по теме» (Знакомство с ООП)

- **Спринт 3 / Тема 2 «Знакомство с ООП» / Урок 5 из 5**
- **Источник:** https://practicum.yandex.ru/trainer/ap-backend-st/lesson/6a603ee8-63e8-4bce-92ec-077e091c8dc5/

## Задача 1. Товары: Product, Kettlebell, Clothing

- `Product(name, quantity)`; `get_basic_info()` → `'<name> (в наличии: <quantity>)'`; `get_full_info()` — заглушка.
- `Kettlebell(Product)`: `__init__(name, quantity, weight)`, `get_full_info()` →
  `'<name> (в наличии: <quantity>). Вес: <weight> кг'`.
- `Clothing(Product)`: `__init__(name, quantity, size)`, `get_full_info()` →
  `'<name> (в наличии: <quantity>). Размер: <size>'`.

Решение: `solution/product_classes.py`. Принято платформой.

## Задача 2. Магазины: Store, MiniStore, WeekendStore, NonStopStore

- `from datetime import datetime`.
- `Store.get_info(text_date)`: `datetime.strptime(text_date, '%d.%m.%Y')`; `is_open(date_object)`;
  возвращает `f'Магазин по адресу {self.address} {text_date} {info}'`, где `info` — `'работает'` или `'не работает'`.
- `MiniStore.is_open`: `date.weekday() < 5` (пн–пт).
- `WeekendStore.is_open`: `date.weekday() >= 5` (сб–вс).
- `NonStopStore.is_open`: всегда `True`.

Решение: `solution/store_classes.py`. Принято платформой.

## Задача 3. Скидки: Customer

- Приватный атрибут `__discount = 10` в `__init__`.
- `set_discount(new_value)`: если значение больше 80 — сохранить 80; ничего не возвращать.
- `get_price(price)`: `round(price * (1 - self.__discount / 100), 2)`.
- Пример: 85 руб. со скидкой 10% → 76.5; после `set_discount(90)` (станет 80%) → 17.0.

Решение: `solution/customer_discount.py`. Принято платформой.

## Критерии приёмки

Все 3 задачи приняты; платформа открыла тему «Python: новый уровень».
