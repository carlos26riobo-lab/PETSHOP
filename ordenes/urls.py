from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("agregar/", views.agregar, name="agregar"),
    path("editar/<int:id>/", views.editar, name="editar"),
    path("eliminar/<int:id>/", views.eliminar, name="eliminar"),
]