from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut_persona']
        labels = {
            'rut_persona': 'Tu RUT',
        }
        widgets = {
            'rut_persona': forms.TextInput(attrs={
                'placeholder': 'Ej: 12345678-K', 
                'class': 'p-2 border border-gray-300 rounded-lg w-full text-center focus:ring-indigo-500 focus:border-indigo-500 transition duration-150'
            })
        }