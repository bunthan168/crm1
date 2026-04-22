

from django.urls import path
from .import views

urlpatterns = [
    path('', views.Index),
    path('MenuDetail/<int:pk>/', views.MenuDetailFunction),
 
]

