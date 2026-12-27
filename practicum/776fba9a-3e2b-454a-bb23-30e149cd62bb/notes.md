# Урок «Распределение адресов по приложениям»

- **Спринт 4 / Тема 2 «Пути и view-функции» / Урок 3 из 4**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/cdb1cc4e-fd21-41a1-85cc-ac88d43092f7/sprints/1085329/topics/92ba9645-3171-4332-8f47-542dd923953e/lessons/776fba9a-3e2b-454a-bb23-30e149cd62bb/
- **Тренажёр:** https://practicum.yandex.ru/trainer/ap-backend-st/lesson/776fba9a-3e2b-454a-bb23-30e149cd62bb/

## Теория

- У каждого приложения может быть свой `urls.py`; корневой `urls.py` подключает их через `include()`.
- Пример:
  ```python
  # anfisa_for_friends/urls.py
  from django.contrib import admin
  from django.urls import include, path

  urlpatterns = [
      path('', include('homepage.urls')),
      path('about/', include('about.urls')),
      path('ice_cream/', include('ice_cream.urls')),
      path('admin/', admin.site.urls),
  ]
  ```
- В `urls.py` приложения пути описываются относительно префикса, указанного в `include()`.
- Чтобы создать файл в IDE тренажёра: правый клик по папке → «Новый файл» → ввести имя;
  после правок нажать «Задеплоить» (кнопка «Проверить» активируется после деплоя).

## Задание 1/3 и 2/3

- Главная страница: `homepage/urls.py` → `path('', views.index, name='index')`;
  корневой `urls.py` → `path('', include('homepage.urls'))`. Принято.
- Страница `about/`: создан `about/urls.py` → `path('', views.description, name='about')`;
  корневой `urls.py` → `path('about/', include('about.urls'))`. Принято.

## Задание 3/3

- Создан `ice_cream/urls.py`:
  ```python
  from django.urls import path

  from . import views

  urlpatterns = [
      path('', views.ice_cream_list, name='ice_cream_list'),
      path('<int:pk>/', views.ice_cream_detail, name='ice_cream_detail'),
  ]
  ```
- В корневом `urls.py` добавлено `path('ice_cream/', include('ice_cream.urls'))`.
- Результат: «Блеск. Маршрутизатор, работающий с тремя приложениями, готов…».

## Критерии приёмки

Все три задания тренажёра приняты.
