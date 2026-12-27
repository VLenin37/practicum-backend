# Урок «Практика по теме» (Итерации и циклы)

- **task-id:** `425fc0ec-9957-48db-bfea-9aaa428f5215`
- **Курс:** Ассоциированные программы: Бэкенд-разработка (`ap-backend-st`)
- **Спринт 1 / Тема 6 «Итерации и циклы» / Урок 7 из 8**
- **Источник:** https://practicum.yandex.ru/trainer/ap-backend-st/lesson/425fc0ec-9957-48db-bfea-9aaa428f5215/

## Задача 1. Отчёт о фасовке пирожных

`print_pack_report(starting_value)` печатает числа от `starting_value` до 1 включительно по убыванию с пометками:

- делится на 3 и 5 → `<число> - расфасуем по 3 или по 5`;
- делится только на 5 → `<число> - расфасуем по 5`;
- делится только на 3 → `<число> - расфасуем по 3`;
- иначе → `<число> - не заказываем!`.

```python
def print_pack_report(starting_value):
    for number in range(starting_value, 0, -1):
        if number % 3 == 0 and number % 5 == 0:
            print(f'{number} - расфасуем по 3 или по 5')
        elif number % 5 == 0:
            print(f'{number} - расфасуем по 5')
        elif number % 3 == 0:
            print(f'{number} - расфасуем по 3')
        else:
            print(f'{number} - не заказываем!')


print_pack_report(31)
```

Классическая задача FizzBuzz; диапазон с отрицательным шагом `range(starting_value, 0, -1)`.

## Задача 2. Канистры для жарких дней

`count_canisters(temperatures_per_day)` возвращает количество дней с температурой 30 °C и выше. Демо-список `forecast_temperatures = [26, 28, 30, 31, 29, 31, 28, 26]`, вывод — `Нужно канистр: 3`.

```python
def count_canisters(temperatures_per_day):
    hot_days_counter = 0
    for temperature in temperatures_per_day:
        if temperature >= 30:
            hot_days_counter += 1
    return hot_days_counter


forecast_temperatures = [26, 28, 30, 31, 29, 31, 28, 26]
canisters = count_canisters(forecast_temperatures)
print(f'Нужно канистр: {canisters}')
```

## Задача 3. Таблица умножения

`print_multiplication_table()` печатает таблицу от 1 до 9: для каждого первого множителя строки `first * second = first * second`, после каждого блока — 10 дефисов `----------`. Функция ничего не возвращает.

```python
def print_multiplication_table():
    for first in range(1, 10):
        for second in range(1, 10):
            print(f'{first} * {second} = {first * second}')
        print('----------')


print_multiplication_table()
```

## Задача 4. Команды чемпионата

`analyze_results(data)` получает список словарей с результатами гонок, печатает заголовок `Команды, участвовавшие в чемпионате:` и отсортированные по алфавиту названия команд в формате `* <команда>`.

```python
def analyze_results(data):
    teams = sorted(data[0].keys())

    print('Команды, участвовавшие в чемпионате:')
    for team in teams:
        print(f'* {team}')
```

Вывод для демо-данных:

```text
Команды, участвовавшие в чемпионате:
* Aston Martin
* Ferrari
* Mercedes
* Williams
```

## Задача 5. Победитель чемпионата

Расширение `analyze_results`: дополнительно суммируются баллы каждой команды по всем гонкам, определяется команда с максимальной суммой и печатается строка `В чемпионате победила команда <команда> с результатом <баллы> баллов`.

```python
def analyze_results(data):
    teams = sorted(data[0].keys())

    print('Команды, участвовавшие в чемпионате:')
    for team in teams:
        print(f'* {team}')

    scores = {}
    for race in data:
        for team, score in race.items():
            if team in scores:
                scores[team] += score
            else:
                scores[team] = score

    winner_team = None
    winner_score = 0
    for team, score in scores.items():
        if score > winner_score:
            winner_score = score
            winner_team = team

    print(
        f'В чемпионате победила команда {winner_team} '
        f'с результатом {winner_score} баллов'
    )
```

Итог по демо-данным: Ferrari — 50, Aston Martin — 40, Williams — 30, Mercedes — 25; строка `В чемпионате победила команда Ferrari с результатом 50 баллов`.

## Критерии приёмки

- Все 5 задач приняты платформой.
- `print_pack_report` использует `range()` с отрицательным шагом.
- `print_multiplication_table` использует вложенные циклы и печатает разделитель после каждого блока.
- `analyze_results` в финальной версии печатает и команды, и победителя.
