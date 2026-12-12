from django.db.models import Count, Q
from django.http import HttpResponseRedirect, JsonResponse
from django.shortcuts import get_object_or_404, render


<<<<<<< HEAD
from .forms import FiltroPersonajesForm, ValoracionForm,HermanoForm
from .models import Casa, Personaje, Temporada, Valoracion, Hermano
=======
from .forms import FiltroPersonajesForm, RegistroForm, ValoracionForm
from .models import Casa, Miembro, Personaje, Temporada, Valoracion
>>>>>>> 563bdf7c7f0f87ad05b07dac69a2fb6a7c1450ba



def index(request):
    # prefetch_related trae todos los personajes en UNA consulta extra,
    # en vez de una consulta por cada casa.
    casas = Casa.objects.prefetch_related("personajes")
    personajes = [casa.personajes.all()[0] for casa in casas if casa.personajes.all()]
    return render(request, "index.html", {"personajes": personajes})


def lista_temporadas(request):
    # annotate calcula el número de personajes en la misma consulta
    # (en la plantilla se usa temporada.num_personajes en vez de .count)
    temporadas = Temporada.objects.annotate(num_personajes=Count("personajes"))
    ranking = Temporada.objects.order_by("-valoracion")[:3]
    return render(request, "temporada_list.html", {"temporadas": temporadas, "ranking" : ranking,})





def lista_personajes(request):
    form = FiltroPersonajesForm(request.GET or None)
    personajes = (
        Personaje.objects.select_related("casa")
        .annotate(num_temporadas=Count("temporadas", distinct=True))
        # ordenados por casa para poder agruparlos con {% regroup %}
        .order_by("casa__nombre", "casa", "nombre")
    )

    filtrando = False
    if form.is_valid():
        casa = form.cleaned_data["casa"]
        temporada = form.cleaned_data["temporada"]
        if casa:
            personajes = personajes.filter(casa=casa)
        if temporada:
            personajes = personajes.filter(temporadas=temporada)
        filtrando = bool(casa or temporada)

    personajes = list(personajes)
    return render(request, "personaje_list.html", {
        "form": form,
        "personajes": personajes,
        "num_personajes": len(personajes),
        "filtrando": filtrando,
    })


def detalle_personaje(request, pk):
    personaje = get_object_or_404(Personaje.objects.select_related("casa"), pk=pk)
    temporadas = personaje.temporadas.all()
    companeros = personaje.casa.personajes.exclude(pk=personaje.pk)
    return render(request, "personaje_detail.html", {
        "personaje": personaje,
        "temporadas": temporadas,
        "companeros": companeros,
    })


def lista_casas(request):
    casas = Casa.objects.annotate(num_personajes=Count("personajes"))
    return render(request, "casa_list.html", {"casas": casas})


def detalle_casa(request, pk):
    casa = get_object_or_404(Casa, pk=pk)
    personajes = casa.personajes.annotate(num_temporadas=Count("temporadas"))
    return render(request, "casa_detail.html", {
        "casa": casa,
        "personajes": personajes,
    })


def buscar(request):
    q = request.GET.get("q", "").strip()
    personajes, casas, temporadas = [], [], []

    if q:
        personajes = Personaje.objects.select_related("casa").filter(
            Q(nombre__icontains=q) | Q(descripcion__icontains=q)
        )
        casas = Casa.objects.filter(
            Q(nombre__icontains=q) | Q(lema__icontains=q) | Q(sede__icontains=q)
        )
        filtro_temporadas = Q(resumen__icontains=q)
        if q.isdigit():
            # si buscan "3" también sale la temporada 3
            filtro_temporadas |= Q(numero=int(q))
        temporadas = Temporada.objects.filter(filtro_temporadas)

    return render(request, "buscar.html", {
        "q": q,
        "personajes": personajes,
        "casas": casas,
        "temporadas": temporadas,
        "total": len(personajes) + len(casas) + len(temporadas),
    })



def registro(request):
    if request.method == "POST":
<<<<<<< HEAD
        
        form = HermanoForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data["nombre"]
            edad = form.cleaned_data["edad"]
            email = form.cleaned_data["email"]
            Hermano.objects.create(nombre=nombre, edad=edad, email=email)
            return HttpResponseRedirect("/registro/?ok=1")
    else:
        
        form = HermanoForm()
=======
        form = RegistroForm(request.POST)
        if form.is_valid():
            # Guardamos el nuevo miembro y volvemos a la página con un aviso
            miembro = form.save()
            return HttpResponseRedirect(f"/registro/?nuevo={miembro.pk}")
    else:
        # GET: formulario vacío
        form = RegistroForm()

    # Si acaba de registrarse alguien, lo buscamos para darle la bienvenida
    nuevo = None
    if request.GET.get("nuevo", "").isdigit():
        nuevo = Miembro.objects.filter(pk=request.GET["nuevo"]).first()

    return render(request, "registro.html", {
        "form": form,
        "nuevo": nuevo,
        "miembros": Miembro.objects.all(),
    })
>>>>>>> 563bdf7c7f0f87ad05b07dac69a2fb6a7c1450ba

   
    nuevo = None
    if request.GET.get("ok"):
        nuevo = Hermano.objects.first()

    
    hermanos = Hermano.objects.all()[:5]
    return render(request, "registro.html", {
        "form": form,
        "nuevo": nuevo,
        "hermanos": hermanos,
    })


def detalle_temporada(request, pk):
    temporada = get_object_or_404(Temporada, pk=pk)

    if request.method == "POST":
     
        form = ValoracionForm(request.POST)
        if form.is_valid():
           
            # Hartu datuak
            nombre = form.cleaned_data["nombre"]
            nota = form.cleaned_data["nota"]
            comentario = form.cleaned_data["comentario"]
            # Sortu balorazioa esanez ze denboraldia den
            Valoracion.objects.create(temporada=temporada, nombre=nombre, nota=nota, comentario=comentario)
            # Recalculamos la nota media de la temporada
            temporada.actualizar_media()
            return HttpResponseRedirect(f"/temporadas/{temporada.pk}/")
    else:
        # GET: formulario vacío
        form = ValoracionForm()

    personajes = temporada.personajes.select_related("casa")
    return render(request, "temporada_detail.html", {
        "temporada": temporada,
        "personajes": personajes,
        "form": form,
        "valoraciones": temporada.valoraciones.all(),
    })



# ---------------------------------------------------------------------------
# API para jQuery (E4b - jQuery avanzado)
# Devuelven JSON en vez de HTML. Las llama $.ajax() desde valoraciones.js
# ---------------------------------------------------------------------------

def _datos_temporada(pk):
    """Media y número de valoraciones, para actualizar las estrellas en el cliente."""
    # Volvemos a leer la temporada para tener la media ya recalculada
    temporada = get_object_or_404(Temporada, pk=pk)
    return {
        "media": temporada.valoracion,
        "porcentaje": temporada.porcentaje_estrellas(),
        "total": temporada.valoraciones.count(),
    }


def api_crear_valoracion(request, pk):
    temporada = get_object_or_404(Temporada, pk=pk)

    if request.method == "POST":
        form = ValoracionForm(request.POST)
        if form.is_valid():
            valoracion = form.save(commit=False)
            valoracion.temporada = temporada
            valoracion.save()
            temporada.actualizar_media() 
            return JsonResponse({
                "ok": True,
                "valoracion": {
                    "id": valoracion.pk,
                    "nombre": valoracion.nombre,
                    "nota": valoracion.nota,
                    "comentario": valoracion.comentario,
                    "fecha": valoracion.fecha.strftime("%d/%m/%Y"),
                },
                "temporada": _datos_temporada(temporada.pk),
            })
        # Formulario con errores: status 400 -> en jQuery salta .fail()
        return JsonResponse({"ok": False, "errores": form.errors}, status=400)

    # Si no es POST (por ejemplo, abrir la URL en el navegador)
    return JsonResponse({"ok": False, "error": "Solo se admite POST"}, status=405)


def api_borrar_valoracion(request, pk):
    valoracion = get_object_or_404(Valoracion, pk=pk)

    # Para que solo los administradores puedean eliminar los comnetariosen /admin/
    if not request.user.is_staff:
        return JsonResponse({"ok": False, "error": "No tienes permiso para borrar"}, status=403)
    
    if request.method == "POST":
        temporada = valoracion.temporada
        temporada_pk = temporada.pk
        valoracion.delete()
        temporada.actualizar_media()
         # delete() del modelo recalcula la media
        return JsonResponse({"ok": True, "temporada": _datos_temporada(temporada_pk)})

    return JsonResponse({"ok": False, "error": "Solo se admite POST"}, status=405)



def api_personajes(request):
    """Devuelve en JSON los personajes filtrados por casa y/o temporada."""
    form = FiltroPersonajesForm(request.GET or None)
    personajes = (
        Personaje.objects.select_related("casa")
        .annotate(num_temporadas=Count("temporadas", distinct=True))
        .order_by("casa__nombre", "casa", "nombre")
    )

    if form.is_valid():
        casa = form.cleaned_data["casa"]
        temporada = form.cleaned_data["temporada"]
        if casa:
            personajes = personajes.filter(casa=casa)
        if temporada:
            personajes = personajes.filter(temporadas=temporada)

    lista = []
    for personaje in personajes:
        # Igual que truncatewords:20 de la plantilla
        palabras = personaje.descripcion.split()
        descripcion = " ".join(palabras[:20])
        if len(palabras) > 20:
            descripcion += " …"

        lista.append({
            "id": personaje.pk,
            "nombre": personaje.nombre,
            "descripcion": descripcion,
            "imagen": personaje.imagen.url if personaje.imagen else None,
            "num_temporadas": personaje.num_temporadas,
            "casa_id": personaje.casa.pk,
            "casa_nombre": personaje.casa.nombre,
        })

    return JsonResponse({"personajes": lista})