# Урок «Практика по теме» (Расширенные возможности Python)

- **Спринт 3 / Тема 4 «Расширенные возможности Python» / Урок 7 из 7**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/5a35d2af-c2b9-46f2-a7d3-9d0e429ba39c/sprints/1085328/topics/bd439ab8-1f1d-4d3b-81ca-ba658c21b148/lessons/2ff148a5-f147-4457-9452-814ef60a8e64/

## Задача 1. Генератор fibonacci(n)

Функция-генератор выдаёт первые `n` чисел Фибоначчи (0, 1, 1, 2, 3, 5, …):

```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
```

Для `fibonacci(10)` печатаются 10 чисел от 0 до 34. Решение: `solution/task_1_fibonacci.py`.
Принято платформой.

## Задача 2. Декоратор obfuscator

Скрывает значения словаря с ключами `name` и `password`:

- в `name` все символы, кроме первого и последнего, заменяются на `*`;
- в `password` все символы заменяются на `*`.

Требование проверки: `wrapper` не принимает аргументов (`def wrapper():`).

Решение: `solution/task_2_obfuscator.py`. Принято платформой.

## Задача 3. Класс User

- `__init__` с `first_name`, `last_name`, `username` (по умолчанию `None`); если не задан никто —
  `ValueError('Необходимо указать параметры пользователя')`.
- `@classmethod with_name(first_name, last_name)` — возвращает `cls(first_name, last_name)`.
- `@classmethod with_username(username)` — если `not cls.is_username_allowed(username)`,
  выбрасывает `ValueError('Некорректное имя пользователя')`, иначе `cls(username=username)`.
- `@staticmethod is_username_allowed(username)` — `not username.startswith('admin')`.
- `@property full_name` — `'first_name last_name'` или `'@username'`.

Решение: `solution/task_3_user.py`. Принято платформой.

## Критерии приёмки

Все 3 задачи приняты; платформа открыла тему «Финальный проект спринта: „Изгиб Питона“».
