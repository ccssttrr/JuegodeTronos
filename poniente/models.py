from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Casa(models.Model):
    nombre = models.CharField(max_length=50)
    lema = models.CharField(max_length=100)
    sede = models.CharField(max_length=50)
    descripcion = models.TextField()
    # null=True, blank=True -> la imagen es opcional
    imagen = models.ImageField(upload_to="imgs/casas/", null=True, blank=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Temporada(models.Model):
    numero = models.IntegerField()
    anio = models.IntegerField()
    resumen = models.TextField()
    imagen = models.ImageField(upload_to="imgs/temporadas/", null=True, blank=True)
    

    class Meta:
        ordering = ["numero"]


    def __str__(temporada):
        return f"Temporada {temporada.numero}"

    def numero_valoraciones(temporada):
        return temporada.valoraciones.count()
    
    def porcentaje_estrellas(temporada):
        return int(temporada.valoracion * 20) #nota maxima es 5 para que sea sobre 100 *20

class Valoracion(models.Model):
    temporada= models.ForeignKey(Temporada, on_delete=models.CASCADE, related_name="valoraciones")
    # la nota va de 0 a 5 (5 estrellas)
    estrellas = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )

    
    def __str__(self):
        return f"{self.temporada} - {self.estrellas} estrellas"



class Personaje(models.Model):
    nombre = models.CharField(max_length=50)
    descripcion = models.TextField()
    # 1:N -> cada personaje pertenece a una casa
    casa = models.ForeignKey(Casa, on_delete=models.CASCADE, related_name="personajes")
    # N:M -> un personaje aparece en varias temporadas
    temporadas = models.ManyToManyField(Temporada, related_name="personajes")
    imagen = models.ImageField(upload_to="imgs/personajes/", null=True, blank=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

    