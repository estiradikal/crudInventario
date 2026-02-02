from django.db import models

class producto(models.Model):
    nombre=models.CharField(max_length=30)
    precio=models.FloatField()
    descripcion=models.TextField()
    fecha=models.DateTimeField(auto_now_add=True)
    actualizacion=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre
