from django.contrib import admin
from .models import Bodega, Producto, Solicitud, DetalleSolicitud

# Configuración para que el Admin se vea ordenado

@admin.register(Bodega)
class BodegaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'direccion')
    search_fields = ('nombre',)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'stock')
    search_fields = ('nombre',)

# Inlines: Permite ver los detalles DENTRO de la solicitud
class DetalleInline(admin.TabularInline):
    model = DetalleSolicitud
    extra = 1

@admin.register(Solicitud)
class SolicitudAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'bodega', 'fecha_creacion', 'estado')
    list_filter = ('estado', 'bodega', 'fecha_creacion')
    inlines = [DetalleInline] # <--- Esto es magia: permite agregar productos ahí mismo

# El detalle suelto (opcional, por si quieres verlo aparte)
admin.site.register(DetalleSolicitud)