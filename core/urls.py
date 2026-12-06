from django.urls import path
from core.views import minha_home  # Ou a view que você criou em core/views.py

urlpatterns = [
    path('', minha_home, name='home'),
]