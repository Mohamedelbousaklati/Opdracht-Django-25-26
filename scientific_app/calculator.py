"""
Wetenschappelijke business-logic voor de scientific_app.

Deze module is bewust losgekoppeld van Django: ze bevat enkel pure functies,
zodat ze identiek werkt in een standalone Python-script (zie het
prototype/) én in een view (views.py). Zo is de logica gemakkelijk te
testen en te hergebruiken.

Bronnen:
- WHO BMI classificatie
- Mifflin MD, St Jeor ST, et al. (1990). Am J Clin Nutr 51(2):241-7.
"""


def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """BMI = gewicht (kg) / lengte^2 (m)."""
    if weight_kg <= 0 or height_cm <= 0:
        raise ValueError("Gewicht en lengte moeten positief zijn.")
    height_m = height_cm / 100
    return round(weight_kg / (height_m ** 2), 2)


def bmi_category(bmi: float) -> str:
    """WHO BMI-categorie."""
    if bmi < 18.5:
        return "Ondergewicht"
    elif bmi < 25:
        return "Normaal gewicht"
    elif bmi < 30:
        return "Overgewicht"
    elif bmi < 35:
        return "Obesitas klasse I"
    elif bmi < 40:
        return "Obesitas klasse II"
    return "Obesitas klasse III"


def calculate_bmr(weight_kg: float, height_cm: float, age: int, sex: str) -> float:
    """Mifflin-St Jeor formule.

    Mannen:  BMR = 10W + 6.25H - 5A + 5
    Vrouwen: BMR = 10W + 6.25H - 5A - 161
    """
    sex = (sex or '').upper().strip()
    if sex not in ('M', 'F'):
        raise ValueError("Geslacht moet 'M' of 'F' zijn.")
    if age <= 0 or age > 120:
        raise ValueError("Leeftijd moet tussen 1 en 120 liggen.")

    base = 10 * weight_kg + 6.25 * height_cm - 5 * age
    bmr = base + 5 if sex == 'M' else base - 161
    return round(bmr, 1)


def daily_calories_sedentary(bmr: float) -> float:
    """Sedentaire activiteitsfactor = 1.2 (Harris-Benedict)."""
    return round(bmr * 1.2, 1)


def health_report(weight_kg: float, height_cm: float, age: int, sex: str) -> dict:
    """Volledig rapport: BMI, categorie, BMR, sedentaire calorieën."""
    bmi = calculate_bmi(weight_kg, height_cm)
    bmr = calculate_bmr(weight_kg, height_cm, age, sex)
    return {
        'bmi': bmi,
        'category': bmi_category(bmi),
        'bmr': bmr,
        'daily_calories': daily_calories_sedentary(bmr),
    }
