# Урок «Практика по теме» (Объекты и классы)

- **Спринт 3 / Тема 1 «Объекты и классы» / Урок 7 из 7**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/5a35d2af-c2b9-46f2-a7d3-9d0e429ba39c/sprints/1085328/topics/27558973-e364-4e06-a8a2-afdf9e83b479/lessons/fdd304ab-93f5-4bde-b418-3983455ad944/

## Задача 1. BacteriaProducer

Класс `BacteriaProducer(max_bacteria)`:

- атрибуты `max_bacteria` (из аргумента) и `current_bacteria_count = 0`;
- `create()`: если `current_bacteria_count == max_bacteria` — напечатать `Нет места под новую бактерию`;
  иначе увеличить счётчик на 1 и напечатать `Добавлена одна бактерия. Бактерий в колонии: <число>`;
- `delete()`: если `current_bacteria_count == 0` — напечатать `В популяции нет бактерий, удалять нечего`;
  иначе уменьшить счётчик на 1 и напечатать `Одна бактерия удалена. Бактерий в колонии: <число>`.

Решение: `solution/task_4_bacteria_producer.py`. Принято платформой.

## Задача 2. MushroomsCollector

Класс `MushroomsCollector`:

- `mushrooms` — атрибут **экземпляра** (создаётся в `__init__`), а не класса: у каждой корзины свой список;
- `is_poisonous(self, mushroom_name)` возвращает `True` для `'Мухомор'` и `'Поганка'`, иначе `False`
  (исправлена ошибка `if mushroom_name == 'Мухомор' or 'Поганка':`, которая всегда была истинной);
- `add_mushroom(self, mushroom_name)` — ядовитый гриб не добавляет и печатает `Нельзя добавить ядовитый гриб`,
  иначе добавляет название в `self.mushrooms`;
- `__str__(self)` возвращает элементы `self.mushrooms` через запятую и пробел: `', '.join(self.mushrooms)`.

Решение: `solution/task_5_mushrooms_collector.py`. Принято платформой.

## Критерии приёмки

Обе задачи приняты; платформа открыла следующую тему «Знакомство с ООП».
