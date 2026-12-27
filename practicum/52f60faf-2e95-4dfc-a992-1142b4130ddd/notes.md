# Урок «Настройка проекта и запуск первых тестов»

- **Спринт 2 / Тема 2 «Pytest» / Урок 2 из 5**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/61e9b795-9e4c-4ffd-9f71-931ef7252bfe/sprints/1085324/topics/61849278-0425-435f-abb3-3655ea97c82f/lessons/52f60faf-2e95-4dfc-a992-1142b4130ddd/

## Теория

- Тесты складывают в папку `tests/`; имя файла должно начинаться с `test_` или заканчиваться на `_test.py`.
- Имя тестовой функции начинается с `test_`.
- Внутри теста используется обычный `assert условие, "сообщение при ошибке"`.
- Пример:
  ```python
  # src/math.py
  def add_sum(a, b):
      return a + b

  # tests/test_math.py
  from src.math import add_sum

  def test_add():
      assert add_sum(3, 3) == 6, 'сумма не равна ожидаемой'
  ```
- Настройки pytest задаются в `pytest.ini` в корне проекта: `testpaths`, `python_files`, `python_functions` и др.
- Запуск: `pytest` (из корня проекта) или точечно `pytest tests/test_math.py`, `pytest tests/test_math.py::test_add`.
- При успешном запуске pytest показывает количество пройденных тестов (`.` PASSED), при провале — трассировку с выражением, фактическим и ожидаемым значением (`AssertionError`, `assert 6 == 5`).
- `assert` можно дополнять сообщением — оно попадёт в отчёт при падении.

## Статус

Теоретический урок без проверяемых заданий; платформа отметила урок как изученный.
