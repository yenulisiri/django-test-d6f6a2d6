from django.urls import path
from . import views

urlpatterns = [
    path('calculate/', views.CalculationAPIView.as_view(), name='calculate'),
    path('last_result/', views.get_last_result, name='last_result'),
    path('clear/', views.clear_calculations, name='clear_calculations'),
    path('history/', views.calculation_history, name='calculation_history'),
]