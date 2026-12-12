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
    # la nota va de 0 a 5 (5 estrellas)
    valoracion = models.FloatField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
    )

    class Meta:
        ordering = ["numero"]


    def __str__(temporada):
        return f"Temporada {temporada.numero}"
    def actualizar_media(self):
        notas = [v.nota for v in self.valoraciones.all()]
        if notas:
            self.valoracion = round(sum(notas) / len(notas), 1)
        else:
            self.valoracion = None
        self.save()

    def porcentaje_estrellas(temporada):
        if temporada.valoracion is None:
            return 0
        return int(temporada.valoracion * 20)  #notia 5 gehinez(100 etik)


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



class Valoracion(models.Model):
    # 1:N -> una temporada tiene muchas valoraciones
    temporada = models.ForeignKey(Temporada, on_delete=models.CASCADE, related_name="valoraciones")
    nombre = models.CharField(max_length=50)
    # nota 1tik 5era
    nota = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    # Iruzkina aukeraaskoa izatea
    comentario = models.TextField(blank=True)
    # auto_now_add=True data gordetzea
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha"]   

    def __str__(self):
        return f"{self.nombre} - {self.temporada} ({self.nota})"
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.temporada.actualizar_media()

    def delete(self, *args, **kwargs):
        temporada = self.temporada
        super().delete(*args, **kwargs)
        temporada.actualizar_media()


<<<<<<< HEAD
class Hermano(models.Model):
    nombre = models.CharField(max_length=50)
    edad = models.IntegerField(validators=[MinValueValidator(16), MaxValueValidator(120)])
=======
class Miembro(models.Model):
    """Persona que se ha registrado (ha jurado los votos de la Guardia de la Noche)."""
    nombre = models.CharField(max_length=50)
    edad = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(120)])
    # unique=True -> no se puede registrar dos veces el mismo email
>>>>>>> 563bdf7c7f0f87ad05b07dac69a2fb6a7c1450ba
    email = models.EmailField(unique=True)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha"]

    def __str__(self):
<<<<<<< HEAD
        return f"{self.nombre} ({self.email})"
=======
        return self.nombre
>>>>>>> 563bdf7c7f0f87ad05b07dac69a2fb6a7c1450ba
