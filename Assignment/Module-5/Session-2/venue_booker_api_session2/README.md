# Venue Booker API — Session 1 + Session 2

## Requirements
- Python 3.10+
- VS Code (optional)

## Setup (Windows)
```bash
python -m venv myenv
myenv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py makemigrations venues
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Django routes:
- GET `/api/cities/`
- GET `/api/organisers/`
- GET `/api/venues/`
- POST `/api/venues/`
- GET/PUT/PATCH/DELETE `/api/venues/<id>/`
- Admin `/admin/`

Create these organiser users in Django admin if you want them listed by `/api/organisers/`:
`asha_organiser`, `rahul_organiser`, `meera_organiser`.

## FastAPI
Open a second terminal, activate the same environment, then:
```bash
cd venue_fastapi
python -m uvicorn main:app --port 8001 --reload
```
FastAPI routes:
- GET `/cities`
- GET `/venues`
- POST `/venues`
- `/docs`

## Notes
- Django uses SQLite; no MySQL installation is needed.
- The six sample Venue records are inserted automatically by the data migration.
- FastAPI keeps venue records in an in-memory Python list; they reset when the server restarts.
