# My Scientific Club — Django MVT

> Opdracht 3 — Data &amp; Application Integration · ODISEE · 2025-2026, semester 2

Een eenvoudige Django-app die het MVT-concept (Model — View — Template)
illustreert door een wetenschappelijke formule (BMI &plus; BMR via
Mifflin-St Jeor) toe te passen. De data wordt opgeslagen in SQLite, klaar
om later door een Cloud SQL database (AWS RDS, GCP Cloud SQL) vervangen
te worden.

## Wetenschappelijke context

| Onderdeel | Formule |
|---|---|
| **BMI** | gewicht (kg) / lengte² (m) |
| **BMR (Mifflin-St Jeor) — Man** | 10·W + 6.25·H − 5·A + 5 |
| **BMR (Mifflin-St Jeor) — Vrouw** | 10·W + 6.25·H − 5·A − 161 |
| **Sedentaire calorieën** | BMR × 1.2 (Harris-Benedict factor) |

| | Waarde |
|---|---|
| **Inputs** (≥ 2) | gewicht, lengte, leeftijd, geslacht |
| **Outputs** (≥ 2) | BMI, WHO-categorie, BMR, sedentaire calorieën/dag |

Bron: Mifflin MD, St Jeor ST, et al. (1990). *A new predictive equation for
resting energy expenditure in healthy individuals.* Am J Clin Nutr 51(2):241-7.

## Projectstructuur

```
my_scientific_club/
├── manage.py
├── requirements.txt
├── db.sqlite3                  ← gegenereerd na 'migrate'
├── my_scientific_club/         ← project package (settings, urls)
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── scientific_app/             ← onze app
    ├── __init__.py
    ├── apps.py
    ├── admin.py
    ├── calculator.py           ← pure formule (M-V-T independent)
    ├── forms.py
    ├── models.py               ← Model (M)
    ├── views.py                ← View   (V)
    ├── urls.py
    ├── tests.py
    ├── migrations/
    ├── static/
    │   └── scientific_app/style.css
    └── templates/
        └── scientific_app/     ← Template (T)
            ├── base.html
            ├── home.html
            ├── health_form.html
            └── history.html
```

## Stappenplan om dit project lokaal te draaien

```bash
# 1. Maak een virtuele omgeving
python -m venv myworld

# 2. Activeer
#    Windows :  myworld\Scripts\activate
#    macOS / Linux:
source myworld/bin/activate

# 3. Installeer Django
pip install -r requirements.txt

# 4. Migrate (maakt db.sqlite3 aan)
python manage.py migrate

# 5. (optioneel) Maak een admin-gebruiker
python manage.py createsuperuser

# 6. Run de server
python manage.py runserver

# 7. Open de browser op:
#    http://127.0.0.1:8000/
```

## URL's in de app

| URL | View | Template |
|---|---|---|
| `/`              | `home`              | `home.html` |
| `/calculate/`    | `calculate_view`    | `health_form.html` |
| `/history/`      | `history`           | `history.html` |
| `/admin/`        | Django admin        | (built-in) |

## Tests draaien

```bash
python manage.py test scientific_app
```

## Git-workflow

```bash
git init
git add .
git commit -m "Initial commit: scientific_app — Django MVT"
git branch -M main
git remote add origin https://github.com/<jouw-username>/my_scientific_club.git
git push -u origin main
```

Indien je met 2 studenten werkt: de tweede student forkt deze repo via
de **Fork**-knop op GitHub.

## Van SQLite naar Cloud SQL

Wanneer de app van lokale SQLite naar een cloud-database overgaat
(GCP Cloud SQL of AWS RDS), volstaat het om de `DATABASES`-instelling
in `my_scientific_club/settings.py` aan te passen:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME':     os.environ['DB_NAME'],
        'USER':     os.environ['DB_USER'],
        'PASSWORD': os.environ['DB_PASSWORD'],
        'HOST':     os.environ['DB_HOST'],
        'PORT':     '5432',
    }
}
```

Geen wijzigingen aan models, views of templates nodig — dat is de kracht
van de Django ORM.
