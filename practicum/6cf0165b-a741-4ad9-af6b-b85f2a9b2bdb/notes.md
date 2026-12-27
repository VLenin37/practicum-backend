# Урок «Lambda-функции»

- **Спринт 3 / Тема 4 «Расширенные возможности Python» / Урок 3 из 7**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/5a35d2af-c2b9-46f2-a7d3-9d0e429ba39c/sprints/1085328/topics/bd439ab8-1f1d-4d3b-81ca-ba658c21b148/lessons/6cf0165b-a741-4ad9-af6b-b85f2a9b2bdb/

## Теория

- **Лямбда-функция** — анонимная функция, записываемая в одну строку:
  `lambda аргументы: выражение`.
- В теле лямбды может быть только одно выражение (без `return`); результат выражения возвращается автоматически.
- Лямбду удобно передавать аргументом в функцию (`say_to_all(lambda name: ..., people)`)
  или сразу вызывать: `(lambda x, y: x * y)(2, 7)`.
- Лямбды подходят для простых функций, которые не будут переиспользоваться; сложную логику лучше
  выносить в обычные `def`.

## Задание 1

`say_to_all(func, sequence)` вызывает `func(item)` для каждого элемента. Нужно двумя вызовами напечатать
`Привет, <имя>!` и `До завтра, <имя>!` для всех имён из списка `people` (6 имён).

```python
people = ['Антон', 'Соня', 'Коля', 'Женя', 'Тоня', 'Стёпа']

def say_to_all(func, sequence):
    for item in sequence:
        func(item)

say_to_all(lambda name: print(f'Привет, {name}!'), people)
say_to_all(lambda name: print(f'До завтра, {name}!'), people)
```

## Задание 2

Для имён на «С» печатать `Здравствуй, <имя>!`, для остальных — `Привет, <имя>!`:

```python
say_to_all(
    lambda name: print(
        f'Здравствуй, {name}!' if name.startswith('С') else f'Привет, {name}!'
    ),
    people
)
```

Решения: `solution/task_1_greetings.py`, `solution/task_2_greetings_by_letter.py`.
Оба задания приняты платформой.

## Критерии приёмки

Демо запущены, оба задания приняты, урок отмечен как пройденный.
