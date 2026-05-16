"""
Forms voor de scientific_app.
Deze form wordt door de view gebruikt om input te valideren en om de UI
in template health_form.html te renderen.
"""
from django import forms

from .models import HealthMeasurement


class HealthMeasurementForm(forms.ModelForm):
    """Input-formulier dat de gebruiker invult in de browser."""

    class Meta:
        model = HealthMeasurement
        fields = ['name', 'weight_kg', 'height_cm', 'age', 'sex']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Bv. "Jan — april 2026"',
            }),
            'weight_kg': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': 1, 'max': 400, 'step': '0.1',
                'placeholder': 'Bv. 70.5',
            }),
            'height_cm': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': 50, 'max': 250, 'step': '0.1',
                'placeholder': 'Bv. 178',
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': 1, 'max': 120,
                'placeholder': 'Bv. 30',
            }),
            'sex': forms.Select(attrs={'class': 'form-input'}),
        }
        labels = {
            'name': 'Naam / label',
            'weight_kg': 'Gewicht (kg)',
            'height_cm': 'Lengte (cm)',
            'age': 'Leeftijd (jaar)',
            'sex': 'Geslacht',
        }
