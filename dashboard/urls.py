from django.urls import path
from . import views 

urlpatterns = [
    path("", views.inicio, name="index"),
    path('/sumar', views.sumar, name="sumar"),
    path('/restar', views.restar, name="restar"),
    path('/clear', views.clear, name="clear")
]

