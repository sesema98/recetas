from django import forms
from .models import Entidad1, Entidad2

class Entidad2Form(forms.ModelForm):
    class Meta:
        model = Entidad2
        fields = ["nombre", "categoria"]
        labels = {"nombre": "Nombre", "categoria": "Dato extra"}

class Entidad1Form(forms.ModelForm):
    class Meta:
        model = Entidad1
        fields = ["nombre", "ingredientes", "tiempo", "relacionado"]
        labels = {
            "nombre": "Nombre",
            "ingredientes": "Ingredientes",
            "tiempo": "Tiempo",
            "relacionado": "Relacionado con",
        }
