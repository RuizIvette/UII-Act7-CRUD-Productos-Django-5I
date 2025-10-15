# app_productos/urls.py

from django.urls import path
from . import views 
urlpatterns = [
    path('', views.index, name='inicio'), 
    path('<int:id>/', views.ver_producto, name='ver_producto'), # Ver detalle de un producto
    path('agregar/', views.agregar_producto, name='agregar_producto'), # Agregar nuevo producto
    path('editar/<int:id>/', views.editar_producto, name='editar_producto'), # Editar producto
    path('borrar/<int:id>/', views.borrar_producto, name='borrar_producto'), # Borrar producto
]