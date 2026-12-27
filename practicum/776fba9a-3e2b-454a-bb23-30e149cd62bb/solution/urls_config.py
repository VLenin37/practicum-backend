# Корневой anfisa_for_friends/urls.py (итог урока 3).

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('homepage.urls')),
    path('about/', include('about.urls')),
    path('ice_cream/', include('ice_cream.urls')),
    path('admin/', admin.site.urls),
]


# homepage/urls.py
# from django.urls import path
# from . import views
# urlpatterns = [path('', views.index, name='index')]

# about/urls.py
# from django.urls import path
# from . import views
# urlpatterns = [path('', views.description, name='about')]

# ice_cream/urls.py
# from django.urls import path
# from . import views
# urlpatterns = [
#     path('', views.ice_cream_list, name='ice_cream_list'),
#     path('<int:pk>/', views.ice_cream_detail, name='ice_cream_detail'),
# ]
