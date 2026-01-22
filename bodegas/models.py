from django.db import models
from django.contrib.auth.models import User

# 1. Tabla de Bodegas
class Bodega(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)

    def __str__(self):
        return self.nombre

# 2. Tabla de Productos (Catálogo)
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    stock = models.PositiveIntegerField(default=0) # Control simple de stock

    def __str__(self):
        return self.nombre

# 3. La Solicitud (Cabecera del pedido)
class Solicitud(models.Model):
    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('APROBADA', 'Aprobada'),
        ('RECHAZADA', 'Rechazada'),
    ]

    # Regla: Usuario ve SUS propias solicitudes
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # Regla: Una solicitud debe pertenecer a una bodega
    bodega = models.ForeignKey(Bodega, on_delete=models.CASCADE)
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='PENDIENTE')

    def __str__(self):
        return f"Solicitud #{self.id} - {self.usuario.username}"

# 4. Detalle de la Solicitud (Qué productos y cuántos)
class DetalleSolicitud(models.Model):
    solicitud = models.ForeignKey(Solicitud, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.cantidad} x {self.producto.nombre}"