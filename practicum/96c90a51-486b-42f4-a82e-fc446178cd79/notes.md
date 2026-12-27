# Урок «Приложения в Django-проекте»

- **Спринт 4 / Тема 1 «Создание проекта» / Урок 4 из 4**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/cdb1cc4e-fd21-41a1-85cc-ac88d43092f7/sprints/1085329/topics/2395e2c6-c2fd-404b-924c-bf0ea970328e/lessons/96c90a51-486b-42f4-a82e-fc446178cd79/
- **Тренажёр:** https://practicum.yandex.ru/trainer/ap-backend-st/lesson/96c90a51-486b-42f4-a82e-fc446178cd79/task/bab82651-17a7-458c-9f0c-803331a8178b/

## Теория

- **Приложение (app)** — модуль Django-проекта, отвечающий за отдельную функциональность.
- Создание приложения: `python manage.py startapp <имя_приложения>`.
- Структура приложения: `apps.py`, `models.py`, `views.py`, `admin.py`, `tests.py`, папка `migrations/`.
- Каждое приложение нужно зарегистрировать в `INSTALLED_APPS` в `settings.py`.
- Рекомендуемый способ — через конфигурирующий класс из `apps.py`:
  `'catalog.apps.CatalogConfig'` (а не просто `'catalog'`).
- Регистрация в `INSTALLED_APPS` включает приложение в проект: Django начинает видеть его модели,
  шаблоны, миграции и т. д.

## Задание

В проекте «Анфиса для друзей» (`anfisa_for_friends`) уже есть приложения `about`, `ice_cream`,
`homepage`. Нужно зарегистрировать их в `anfisa_for_friends/settings.py`.

Добавлено в `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'about.apps.AboutConfig',
    'homepage.apps.HomepageConfig',
    'ice_cream.apps.IceCreamConfig',
]
```

Результат платформы: «Приложения в вашем проекте успешно подключены, хотя это пока незаметно:
приложения пусты. Но это уже скоро изменится!»

## Критерии приёмки

Все три приложения зарегистрированы через свои `AppConfig`-классы; задание принято тренажёром.
