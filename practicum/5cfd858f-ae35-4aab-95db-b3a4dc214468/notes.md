# Урок «Декораторы»

- **Спринт 3 / Тема 4 «Расширенные возможности Python» / Урок 4 из 7**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/5a35d2af-c2b9-46f2-a7d3-9d0e429ba39c/sprints/1085328/topics/bd439ab8-1f1d-4d3b-81ca-ba658c21b148/lessons/5cfd858f-ae35-4aab-95db-b3a4dc214468/

## Теория

- Функции в Python — объекты: их можно передавать как аргументы, возвращать из функций и хранить в переменных.
- Функция без скобок — объект функции; со скобками — результат её вызова.
- Функция может быть определена внутри другой функции.
- **Декоратор** — функция, которая принимает другую функцию, меняет её поведение и возвращает новую функцию
  (`wrapper`). Синтаксис: `@имя_декоратора` перед объявлением декорируемой функции.
  ```python
  def decorator(func):
      def wrapper(*args, **kwargs):
          result = func(*args, **kwargs)
          return result
      return wrapper
  ```
- Декоратор должен быть объявлен до декорируемой функции; возвращать callable-объект.
- Готовые декораторы: `@time_of_function`, `@functools.lru_cache` (кеширование результатов) и др.

## Задача

Написать декоратор `format_float_return()`: если декорируемая функция возвращает `float`, округлить
значение до двух знаков после точки (`round(result, 2)`); иначе вернуть результат без изменений.

```python
from random import choice, uniform


def format_float_return(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, float):
            return round(result, 2)
        return result
    return wrapper
```

Решение: `solution/task_1_format_float_return.py`. Принято платформой.

## Критерии приёмки

Демо запущены, задание принято, урок отмечен как пройденный.
