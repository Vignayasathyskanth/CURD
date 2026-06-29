from django.urls import path
from . import views

urlpatterns = [
    path('', views.register, name='register'),
    path('display/', views.display, name='display'),
    path('delete/<int:id>/', views.delete, name='delete'),
]   