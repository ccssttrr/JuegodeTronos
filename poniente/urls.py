from django.urls import path

from . import views

# Cada miembro añade aquí solo sus rutas (avisad por el grupo antes de subirlo).
urlpatterns = [
    path('', views.index, name='index'),
    path('temporadas/', views.lista_temporadas, name='temporada_list'),
    path('temporadas/<int:pk>/', views.detalle_temporada, name='temporada_detail'),
    path('personajes/', views.lista_personajes, name='personaje_list'),
    path('personajes/<int:pk>/', views.detalle_personaje, name='personaje_detail'),
    path('casas/', views.lista_casas, name='casa_list'),
    path('casas/<int:pk>/', views.detalle_casa, name='casa_detail'),
        path('buscar/', views.buscar, name='buscar'),
    path('registro/', views.registro, name='registro'),
    # API JSON para jQuery/AJAX 
    path('api/temporadas/<int:pk>/valoraciones/', views.api_crear_valoracion, name='api_crear_valoracion'),
    path('api/valoraciones/<int:pk>/borrar/', views.api_borrar_valoracion, name='api_borrar_valoracion'),
    path('api/personajes/', views.api_personajes, name='api_personajes'),
]
