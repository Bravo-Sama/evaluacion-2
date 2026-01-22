from django.urls import path
from . import views

urlpatterns = [
    # --- RUTA DE REGISTRO (NUEVA) ---
    path('registro/', views.registro, name='registro'),

    # Rutas principales
    path('', views.lista_mis_solicitudes, name='lista'),
    path('nueva/', views.nueva_solicitud, name='nueva'),

    # Rutas de Bodegas
    path('bodegas/', views.lista_bodegas, name='lista_bodegas'),
    path('bodegas/crear/', views.crear_bodega, name='crear_bodega'),
    path('bodegas/editar/<int:id>/', views.editar_bodega, name='editar_bodega'),
    path('bodegas/borrar/<int:id>/', views.borrar_bodega, name='borrar_bodega'),

    # Rutas de Productos
    path('productos/', views.lista_productos, name='lista_productos'),
    path('productos/crear/', views.crear_producto, name='crear_producto'),
    path('productos/editar/<int:id>/', views.editar_producto, name='editar_producto'),
    path('productos/borrar/<int:id>/', views.borrar_producto, name='borrar_producto'),
]