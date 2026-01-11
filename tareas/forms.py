from django import forms
from django.utils.timezone import now
from .models import Tarea

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = [
            'titulo',
            'descripcion',
            'tipo',
            'participantes',
            'fecha_entrega',
            'requiere_validacion'
        ]

    def clean_fecha_entrega(self):
        fecha = self.cleaned_data['fecha_entrega']
        if fecha <= now():
            raise forms.ValidationError(
                "La fecha de entrega debe ser posterior a hoy"
            )
        return fecha
