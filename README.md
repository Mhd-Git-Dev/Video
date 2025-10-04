## YT-like Video App (Django)

Projet de base pour un lecteur de vidéos avec une interface type YouTube.

### Prérequis
- Python 3.10+
- Windows PowerShell ou Git Bash

### Installation
```bash
cd C:\Users\33652\Desktop\Dev\web\video
py -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\pip install -r requirements.txt
```

### Lancer le projet
```bash
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py runserver
```

Ouvrir `http://127.0.0.1:8000`.

### Structure
- `videos` : app principale avec la page d'accueil
- `templates/` : templates Django (`base.html`, `videos/home.html`)
- `static/styles.css` : styles minimalistes

### Production (notes)
- `whitenoise` est configuré pour servir les fichiers statiques.
- Exécuter `python manage.py collectstatic` avant déploiement.

