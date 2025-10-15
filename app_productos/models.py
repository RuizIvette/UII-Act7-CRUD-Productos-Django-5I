from django.db import models

# Create your models here.
class Producto(models.Model):
    nombre_producto = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50) # Ejemplo: "Alimento", "Juguetes", "Accesorios"
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00) # Añadimos default
    stock = models.IntegerField(default=0) # Añadimos default
    descripcion = models.TextField()

    def __str__(self):
        return f'{self.nombre_producto} ({self.categoria})'