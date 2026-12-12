from django.contrib import admin
<<<<<<< HEAD
from .models import Casa, Personaje, Temporada, Valoracion,Hermano
=======

from .models import Casa, Miembro, Personaje, Temporada, Valoracion
>>>>>>> 563bdf7c7f0f87ad05b07dac69a2fb6a7c1450ba


@admin.register(Casa)
class CasaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "lema", "sede")
    search_fields = ("nombre", "sede")


@admin.register(Temporada)
class TemporadaAdmin(admin.ModelAdmin):
    list_display = ("numero", "anio")


@admin.register(Personaje)
class PersonajeAdmin(admin.ModelAdmin):
    list_display = ("nombre", "casa")
    list_filter = ("casa", "temporadas")
    search_fields = ("nombre",)
    filter_horizontal = ("temporadas",)

admin.site.register(Valoracion)
<<<<<<< HEAD
admin.site.register(Hermano)
=======


@admin.register(Miembro)
class MiembroAdmin(admin.ModelAdmin):
    list_display = ("nombre", "edad", "email", "fecha")
    search_fields = ("nombre", "email")
>>>>>>> 563bdf7c7f0f87ad05b07dac69a2fb6a7c1450ba
