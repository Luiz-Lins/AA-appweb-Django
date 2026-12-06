from django.urls import path
from .views import cardapio_view

urlpatterns = [
    path('', cardapio_view, name='cardapio'),
]