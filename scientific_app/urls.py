"""URL-configuratie voor de scientific_app."""
from django.urls import path

from . import views

app_name = 'scientific_app'

urlpatterns = [
    path('', views.home, name='home'),
    path('calculate/', views.calculate_view, name='calculate'),
    path('history/', views.history, name='history'),
    path('history/delete/<int:pk>/', views.delete_measurement, name='delete'),
]
