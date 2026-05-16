"""Unit tests voor de wetenschappelijke formule en de views."""
from django.test import TestCase
from django.urls import reverse

from .calculator import (
    bmi_category, calculate_bmi, calculate_bmr,
    daily_calories_sedentary, health_report,
)
from .models import HealthMeasurement


class CalculatorTests(TestCase):
    """Tests voor de pure formule (calculator.py)."""

    def test_bmi_normal(self):
        self.assertAlmostEqual(calculate_bmi(70, 178), 22.09, places=2)

    def test_bmi_underweight(self):
        self.assertAlmostEqual(calculate_bmi(50, 170), 17.30, places=2)

    def test_bmi_invalid(self):
        with self.assertRaises(ValueError):
            calculate_bmi(0, 170)

    def test_bmi_categories(self):
        self.assertEqual(bmi_category(17), "Ondergewicht")
        self.assertEqual(bmi_category(22), "Normaal gewicht")
        self.assertEqual(bmi_category(27), "Overgewicht")
        self.assertEqual(bmi_category(32), "Obesitas klasse I")
        self.assertEqual(bmi_category(45), "Obesitas klasse III")

    def test_bmr_male(self):
        # 70 kg, 178 cm, 30 jaar, M -> 10*70 + 6.25*178 - 5*30 + 5
        # = 700 + 1112.5 - 150 + 5 = 1667.5
        self.assertEqual(calculate_bmr(70, 178, 30, 'M'), 1667.5)

    def test_bmr_female(self):
        # 60 kg, 165 cm, 25 jaar, F -> 10*60 + 6.25*165 - 5*25 - 161
        # = 600 + 1031.25 - 125 - 161 = 1345.25
        self.assertAlmostEqual(calculate_bmr(60, 165, 25, 'F'), 1345.2, places=1)

    def test_bmr_invalid_sex(self):
        with self.assertRaises(ValueError):
            calculate_bmr(70, 178, 30, 'X')

    def test_daily_calories(self):
        self.assertEqual(daily_calories_sedentary(2000), 2400.0)

    def test_full_report(self):
        rep = health_report(70, 178, 30, 'M')
        self.assertEqual(rep['category'], 'Normaal gewicht')
        self.assertEqual(rep['bmi'], 22.09)
        self.assertEqual(rep['bmr'], 1667.5)


class ViewTests(TestCase):
    """Integratietests voor de views (V in MVT)."""

    def test_home_page(self):
        response = self.client.get(reverse('scientific_app:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Scientific Club')

    def test_calculate_get(self):
        response = self.client.get(reverse('scientific_app:calculate'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Gewicht')

    def test_calculate_post(self):
        response = self.client.post(reverse('scientific_app:calculate'), {
            'name': 'Testpersoon',
            'weight_kg': 70,
            'height_cm': 178,
            'age': 30,
            'sex': 'M',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(HealthMeasurement.objects.count(), 1)
        m = HealthMeasurement.objects.first()
        self.assertEqual(m.bmi, 22.09)
        self.assertEqual(m.category, 'Normaal gewicht')

    def test_history_view(self):
        HealthMeasurement.objects.create(
            name='X', weight_kg=70, height_cm=178, age=30, sex='M',
            bmi=22.09, category='Normaal gewicht',
            bmr=1667.5, daily_calories=2001.0,
        )
        response = self.client.get(reverse('scientific_app:history'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'X')
