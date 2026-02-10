Quick Django scaffold added to the repository for migration from Flask.

To finish setup locally:

1. Create and activate a virtualenv

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run migrations and create superuser

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

3. Run the dev server

```powershell
python manage.py runserver
```

Notes:
- Added minimal `yenzproject` settings and two apps: `users`, `rentals`.
- API endpoints under `/api/` mimic previous frontend expectations.
- You may need to adjust import paths or settings to match your environment.
