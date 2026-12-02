from django import forms

from .models import Casa, Temporada, Valoracion


class FiltroPersonajesForm(forms.Form):
    """Filtros de la lista de personajes. Se envía por GET (?casa=1&temporada=2)."""

    casa = forms.ModelChoiceField(
        queryset=Casa.objects.all(),
        required=False,
        empty_label="Todas las casas",
        label="Casa",
    )
    temporada = forms.ModelChoiceField(
        queryset=Temporada.objects.all(),
        required=False,
        empty_label="Todas las temporadas",
        label="Temporada",
    )

class ValoracionForm(forms.ModelForm):
    """Formulario para valorar una temporada. Los campos salen del modelo Valoracion."""

    class Meta:
        model = Valoracion
        fields = ["nombre", "nota", "comentario"]