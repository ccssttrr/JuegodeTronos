from django.db.models import Count, Q
from django.shortcuts import get_object_or_404,redirect, render

from .forms import FiltroPersonajesForm, ValoracionForm
from .models import Casa, Personaje, Temporada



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
    return render(request, "temporada_list.html", {"temporadas": temporadas})


def detalle_temporada(request, pk):
    temporada = get_object_or_404(Temporada, pk=pk)
    personajes = temporada.personajes.select_related("casa")
    return render(request, "temporada_detail.html", {
        "temporada": temporada,
        "personajes": personajes,
    })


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
        # El formulario se ha enviado: volvemos a la portada
        return redirect("index")
    # Si es GET (se entra en la página): se muestra el formulario vacío
    return render(request, "registro.html")



def detalle_temporada(request, pk):
    temporada = get_object_or_404(Temporada, pk=pk)

    if request.method == "POST":
     
        form = ValoracionForm(request.POST)
        if form.is_valid():
           
            valoracion = form.save(commit=False)
            valoracion.temporada = temporada
            valoracion.save()

         #Batasbestekoa kalkulatzeko
            notas = [v.nota for v in temporada.valoraciones.all()]
            temporada.valoracion = round(sum(notas) / len(notas), 1)
            temporada.save()

         
            return redirect("temporada_detail", pk=temporada.pk)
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