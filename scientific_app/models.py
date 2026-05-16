"""
Models voor de scientific_app.

Het 'M' in MVT — elke berekening die door een gebruiker wordt uitgevoerd,
wordt persistent opgeslagen in SQLite (later vervangbaar door Cloud SQL).
"""
from django.db import models


class HealthMeasurement(models.Model):
    """Eén berekening van BMI + BMR voor een persoon."""

    SEX_CHOICES = [
        ('M', 'Man'),
        ('F', 'Vrouw'),
    ]

    # === INPUT VELDEN (>= 2, hier 4) ===================================
    name = models.CharField(
        max_length=100,
        help_text="Naam of label van de meting (bv. 'Jan — april 2026').",
    )
    weight_kg = models.FloatField(
        help_text="Gewicht in kilogram.",
    )
    height_cm = models.FloatField(
        help_text="Lengte in centimeter.",
    )
    age = models.PositiveIntegerField(
        help_text="Leeftijd in jaren.",
    )
    sex = models.CharField(
        max_length=1,
        choices=SEX_CHOICES,
        default='M',
        help_text="Biologisch geslacht (nodig voor de Mifflin-St Jeor formule).",
    )

    # === OUTPUT VELDEN (>= 2, hier 4) ==================================
    bmi = models.FloatField(
        null=True, blank=True,
        help_text="Berekende BMI (kg/m^2).",
    )
    category = models.CharField(
        max_length=30, blank=True,
        help_text="WHO BMI-categorie.",
    )
    bmr = models.FloatField(
        null=True, blank=True,
        help_text="Basaal metabolisme (kcal/dag).",
    )
    daily_calories = models.FloatField(
        null=True, blank=True,
        help_text="Aanbevolen calorieën bij sedentair leven (kcal/dag).",
    )

    # === METADATA ======================================================
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Tijdstip waarop de berekening werd opgeslagen.",
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Health measurement'
        verbose_name_plural = 'Health measurements'

    def __str__(self):
        return f"{self.name} — BMI {self.bmi} ({self.category})"
