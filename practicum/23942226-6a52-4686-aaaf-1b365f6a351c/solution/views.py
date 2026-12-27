# Фрагменты файлов views.py (итог урока 4).

from django.http import HttpResponse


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
