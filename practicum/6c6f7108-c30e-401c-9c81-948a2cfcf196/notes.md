# Урок «Создание Django-проекта»

- **Спринт 4 / Тема 1 «Создание проекта» / Урок 3 из 4**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/cdb1cc4e-fd21-41a1-85cc-ac88d43092f7/sprints/1085329/topics/2395e2c6-c2fd-404b-924c-bf0ea970328e/lessons/6c6f7108-c30e-401c-9c81-948a2cfcf196/

## Теория

- Установка Django в виртуальное окружение: `pip install django`.
- Создание проекта: `django-admin startproject <имя_проекта>` или
  `django-admin startproject <имя_проекта> .` (в текущей папке).
- Структура проекта:
  ```
  anfisa_for_friends/
  ├── manage.py
  └── anfisa_for_friends/
      ├── __init__.py
      ├── settings.py
      ├── urls.py
      ├── asgi.py
      └── wsgi.py
  ```
- `manage.py` — утилита управления проектом (запуск сервера, миграции, создание приложений).
- `settings.py` — настройки проекта (`INSTALLED_APPS`, `DATABASES`, `TEMPLATES`, `MIDDLEWARE`,
  `ROOT_URLCONF`, `STATIC_URL` и др.).
- `urls.py` — корневая схема URL; `wsgi.py`/`asgi.py` — точки входа для веб-серверов.
- Запуск сервера разработки: `python manage.py runserver`.
- Применение миграций: `python manage.py migrate`.
- Знать конкретную версию Django необязательно: основные принципы фреймворка почти не меняются
  от версии к версии; актуальные версии — в документации.

## Статус

Теоретический урок без проверяемых заданий; платформа отметила урок как изученный.
