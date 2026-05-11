
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add-trade/', views.add_trade, name='add_trade'),
]
