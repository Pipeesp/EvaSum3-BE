from django.urls import path
from .views import sala_list, reservar_sala, sala_detail

urlpatterns = [
    path('', sala_list, name='sala_list'),
    path('sala/<int:sala_id>/', sala_detail, name='sala_detail'),
    path('reservar/<int:sala_id>/', reservar_sala, name='reservar_sala'),
]