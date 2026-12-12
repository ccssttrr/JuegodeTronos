from django import forms

<<<<<<< HEAD
from .models import Casa, Temporada, Valoracion, Hermano
=======
from .models import Casa, Miembro, Temporada, Valoracion
>>>>>>> 563bdf7c7f0f87ad05b07dac69a2fb6a7c1450ba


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


<<<<<<< HEAD
class HermanoForm(forms.ModelForm):
    """Formulario de registro. Los campos salen del modelo Hermano."""

    class Meta:
        model = Hermano
        fields = ["nombre", "edad", "email"]
=======
class RegistroForm(forms.ModelForm):
    """Formulario de registro. Repite en el servidor lo que comprueba registro.js."""

    class Meta:
        model = Miembro
        fields = ["nombre", "edad", "email"]
        error_messages = {
            "email": {"unique": "Ya hay un miembro registrado con este email."},
        }

    def clean_nombre(self):
        nombre = self.cleaned_data["nombre"].strip()
        if len(nombre) < 2:
            raise forms.ValidationError("Escribe un nombre (mínimo 2 caracteres).")
        return nombre

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if not email.endswith("@gmail.com"):
            raise forms.ValidationError("El email tiene que terminar en @gmail.com")
        return email
>>>>>>> 563bdf7c7f0f87ad05b07dac69a2fb6a7c1450ba
