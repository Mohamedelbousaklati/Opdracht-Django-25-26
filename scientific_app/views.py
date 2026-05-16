"""
Views voor de scientific_app.

De 'V' in MVT — verbindt het Model (HealthMeasurement) met de Templates
(home.html, health_form.html, history.html). De zuivere wetenschappelijke
formule wordt geïmporteerd uit calculator.py, zodat we hier alleen de
HTTP-request-logica hebben (Single Responsibility).
"""
from django.shortcuts import render, redirect

from .calculator import health_report
from .forms import HealthMeasurementForm
from .models import HealthMeasurement


def home(request):
    """Landingspagina van de scientific club."""
    context = {
        'measurement_count': HealthMeasurement.objects.count(),
    }
    return render(request, 'scientific_app/home.html', context)


def calculate_view(request):
    """Toont het invulformulier en berekent BMI + BMR bij submit.

    GET  -> rendert een leeg formulier.
    POST -> valideert, berekent, slaat op in DB, toont het resultaat.
    """
    result = None

    if request.method == 'POST':
        form = HealthMeasurementForm(request.POST)
        if form.is_valid():
            # Inputs uit het formulier
            measurement = form.save(commit=False)

            # === De wetenschappelijke formule toepassen ================
            report = health_report(
                weight_kg=measurement.weight_kg,
                height_cm=measurement.height_cm,
                age=measurement.age,
                sex=measurement.sex,
            )

            # Outputs vullen en opslaan in SQLite
            measurement.bmi = report['bmi']
            measurement.category = report['category']
            measurement.bmr = report['bmr']
            measurement.daily_calories = report['daily_calories']
            measurement.save()

            result = measurement
            # Reset het formulier zodat de gebruiker een nieuwe meting kan doen
            form = HealthMeasurementForm()
    else:
        form = HealthMeasurementForm()

    context = {
        'form': form,
        'result': result,
    }
    return render(request, 'scientific_app/health_form.html', context)


def history(request):
    """Lijst van alle eerdere metingen (uit SQLite/Cloud SQL)."""
    if request.method == 'POST':
        measurement_id = request.POST.get('measurement_id')
        if measurement_id:
            HealthMeasurement.objects.filter(pk=measurement_id).delete()
        return redirect('scientific_app:history')

    measurements = HealthMeasurement.objects.all()
    context = {
        'measurements': measurements,
    }
    return render(request, 'scientific_app/history.html', context)


def delete_measurement(request, pk):
    """Verwijder een meting (POST-only voor veiligheid)."""
    if request.method == 'POST':
        HealthMeasurement.objects.filter(pk=pk).delete()
    return redirect('scientific_app:history')
