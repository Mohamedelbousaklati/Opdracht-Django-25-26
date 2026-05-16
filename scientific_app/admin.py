"""Registratie van het HealthMeasurement model in de Django admin."""
from django.contrib import admin

from .models import HealthMeasurement


@admin.register(HealthMeasurement)
class HealthMeasurementAdmin(admin.ModelAdmin):
    list_display = ('name', 'sex', 'age', 'weight_kg', 'height_cm',
                    'bmi', 'category', 'bmr', 'created_at')
    list_filter = ('sex', 'category')
    search_fields = ('name',)
    readonly_fields = ('bmi', 'category', 'bmr', 'daily_calories', 'created_at')
