from django.db import models

class Personaje(models.Model):
    # Atributos obligatorios del parcial
    nombre_personaje = models.CharField(max_length=150)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='personajes/', blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    # Atributos personalizados
    stand = models.CharField(max_length=150, blank=True, null=True)
    parte = models.CharField(max_length=100)
    afiliacion = models.CharField(max_length=150)
    estado = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre_personaje
