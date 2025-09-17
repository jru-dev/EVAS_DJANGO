from django.db import models

#cree el modelo libro 
class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    publicacion = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

