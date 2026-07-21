from django import forms
from .models import OrdenServicio

class OrdenServicioForm(forms.ModelForm):
    class Meta:
        model = OrdenServicio
        fields = "__all__"

        widgets = {
            "propietario": forms.TextInput(attrs={"class": "form-control"}),
            "mascota": forms.TextInput(attrs={"class": "form-control"}),
            "especie": forms.TextInput(attrs={"class": "form-control"}),
            "servicio": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "fecha": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "estado": forms.TextInput(attrs={"class": "form-control"}),
        }