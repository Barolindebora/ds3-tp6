from django.urls import path
from apps.estudiante.views import vista_home

urlpatterns=[
    path('', vista_home, name='home'),
]