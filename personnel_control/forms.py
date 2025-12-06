from django import forms
from .models import StatusChange, Personnel


class StatusChangeForm(forms.ModelForm):
    """Formulario para registrar cambios de estado"""
    
    class Meta:
        model = StatusChange
        fields = ['personal', 'estado', 'observaciones']
        widgets = {
            'personal': forms.Select(attrs={'class': 'form-select'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'observaciones': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Observaciones opcionales...'
            }),
        }
        labels = {
            'personal': 'Seleccionar Personal',
            'estado': 'Nuevo Estado',
            'observaciones': 'Observaciones',
        }


class StatusChangeEditForm(forms.ModelForm):
    """Formulario para editar cambios de estado (solo admin)"""
    
    class Meta:
        model = StatusChange
        fields = ['personal', 'estado', 'observaciones']
        widgets = {
            'personal': forms.Select(attrs={'class': 'form-select'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'observaciones': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
        }
