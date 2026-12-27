# Урок «Практика по теме» (Python: новый уровень)

- **Спринт 3 / Тема 3 «Python: новый уровень» / Урок 10 из 10**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/5a35d2af-c2b9-46f2-a7d3-9d0e429ba39c/sprints/1085328/topics/bcf1707b-44c0-4167-8388-a343369a3184/lessons/61de8dfe-0e88-461e-a47c-4101755ccca3/
- **Тренажёр:** https://practicum.yandex.ru/trainer/ap-backend-st/lesson/61de8dfe-0e88-461e-a47c-4101755ccca3/

## Задача 1. Проверка формата дат

- `validate_record(name: str, birthdate: str) -> bool`: `datetime.strptime(birthdate, '%d.%m.%Y')`;
  при `ValueError` печатает `Некорректный формат даты в записи: <name>, <birthdate>` и возвращает `False`,
  иначе `True`.
- `process_people(entries: list[tuple]) -> dict`: счётчики `good_count`/`bad_count`, распаковка кортежей,
  вызов `validate_record()`, возврат `{'good': good_count, 'bad': bad_count}`.
- Для демо-данных: 3 некорректные записи (Акакій Башмачкинъ, Яков Степанов, Евгений Женин) и
  2 корректные (Потап Алексеев, Кондрат Александров).

Решение: `solution/task_1_validate_records.py`. Принято платформой.

## Задача 2. Даты для занятий рисованием

Исправлены ошибки в `choose_days()`:

- диапазон дней — `range(1, 16)` (с 1 по 15 включительно, а не 0–14);
- индекс `sorted_days[i - 1]` вместо `sorted_days[i]` (иначе IndexError и сдвиг дней);
- формат даты `'%d.%m.%Y'` (месяц `%m`, а не минуты `%M`).

Решение: `solution/task_2_choose_days.py`. Принято платформой.

## Критерии приёмки

Обе задачи приняты; платформа открыла тему «Расширенные возможности Python».
