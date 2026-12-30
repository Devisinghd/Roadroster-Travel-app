from django.urls import path
from . import views
urlpatterns = [
    path('add_machine/', views.addmachine, name='add_machine'),
    path('add_rate/', views.addrate, name='add_rate'),
    path('add_farmer/', views.addfarmer, name='add_farmer'),
    path('dashboard/', views.dashboard, name='dashboard'),
]