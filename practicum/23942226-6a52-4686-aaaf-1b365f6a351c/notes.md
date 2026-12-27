# Урок «View-функции: от запроса до ответа»

- **Спринт 4 / Тема 2 «Пути и view-функции» / Урок 4 из 4**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/cdb1cc4e-fd21-41a1-85cc-ac88d43092f7/sprints/1085329/topics/92ba9645-3171-4332-8f47-542dd923953e/lessons/23942226-6a52-4686-aaaf-1b365f6a351c/
- **Тренажёр:** https://practicum.yandex.ru/trainer/ap-backend-st/lesson/23942226-6a52-4686-aaaf-1b365f6a351c/

## Теория

- Порядок обработки запроса: Django читает `urlpatterns` → находит подходящий путь → вызывает
  view-функцию → получает ответ; если пути нет — возвращает 404.
- **View-функция** первым аргументом принимает `HttpRequest`, а возвращает `HttpResponse`.
- `HttpRequest.path` — относительный путь запроса; `HttpRequest.method` — метод (`GET`, `POST`, ...).
- `HttpResponse('текст')` — ответ с текстом/HTML; можно управлять статусом и заголовками.
- View-функции хранят в `views.py` каждого приложения.

## Задание

Дополнить view-функции, чтобы по адресам выводился текст:

| Адрес | Текст |
| --- | --- |
| `/` | `Главная страница` |
| `/about/` | `Описание проекта` |
| `/ice_cream/` | `Каталог мороженого` |
| `/ice_cream/<pk>/` | `Мороженое номер <pk>` |

## Решение

```python
# homepage/views.py
def index(request):
    return HttpResponse('Главная страница')

# about/views.py
def description(request):
    return HttpResponse('Описание проекта')

# ice_cream/views.py
def ice_cream_detail(request, pk):
    return HttpResponse(f'Мороженое номер {pk}')


def ice_cream_list(request):
    return HttpResponse('Каталог мороженого')
```

Файл: `solution/views.py`. Результат платформы: «Запрос принимается, ответ отправляется, всё работает.
Входит и замечательно выходит!»

## Критерии приёмки

Все адреса возвращают требуемый текст; задание принято тренажёром.
