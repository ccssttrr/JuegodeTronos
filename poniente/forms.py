from django import forms

from .models import Casa, Miembro, Temporada, Valoracion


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

#Servidoriak ondo balioztatu izateko ez bakarrik bezeruan(garrantxitxua!!)
    def clean_nombre(self):
        nombre = self.cleaned_data["nombre"].strip()
        if len(nombre) < 2:
            raise forms.ValidationError("Escribe un nombre (mínimo 2 caracteres).")
        return nombre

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
