# Фрагмент файла anfisa_for_friends/settings.py
# Использовано в задании тренажёра «Приложения в Django-проекте».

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
