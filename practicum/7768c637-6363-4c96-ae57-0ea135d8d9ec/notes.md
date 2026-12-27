# Урок «Собственные классы и объекты»

- **Спринт 3 / Тема 1 «Объекты и классы» / Урок 3 из 7**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/5a35d2af-c2b9-46f2-a7d3-9d0e429ba39c/sprints/1085328/topics/27558973-e364-4e06-a8a2-afdf9e83b479/lessons/7768c637-6363-4c96-ae57-0ea135d8d9ec/

## Теория

- Собственный класс объявляется ключевым словом `class`:
  ```python
  class Phone:
      pass
  ```
- Пустой класс создаётся с телом `pass`.
- Имя класса — в стиле **CamelCase** («ВерблюжийРегистр»): каждое слово с большой буквы,
  без пробелов и подчёркиваний; существительное, понятное и информативное, без неочевидных сокращений,
  не совпадающее с именами встроенных типов (`str`, `list` и т. п.).
- Удачные имена классов: `RocketScience`, `UserAccount`, `Phone`.
- Неудачные: `data`, `info_extraction`, `KLA`, `Str`.
- Экземпляр класса создаётся вызовом класса как функции: `my_phone = Phone()`.
- `type(my_phone)` → `<class '__main__.Phone'>`.

## Задание

- Описать пустой класс `Employee`.
- Создать два экземпляра класса `Employee` — `manager` и `developer`.

Решение (принято платформой):

```python
class Employee:
    pass


manager = Employee()
developer = Employee()
```

## Критерии приёмки

Квиз об именах классов сдан (RocketScience, UserAccount, Phone); задание принято.
