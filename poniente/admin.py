from django.contrib import admin

from .models import Casa, Personaje, Temporada, Valoracion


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


@admin.register(Valoracion)
class ValoracionAdmin(admin.ModelAdmin):
    list_display = ("temporada", "nombre", "nota", "fecha")
    list_filter = ("temporada",)