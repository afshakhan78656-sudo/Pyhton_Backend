# Suraksha Vaccination Centre API

A simple Django + Django REST Framework case-study project using SQLite.

## 1. Requirements

- Python 3.10 or newer
- pip

## 2. Setup on Windows

Open Command Prompt in this project folder:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

Open these URLs:

- API slots: http://127.0.0.1:8000/api/v1/slots/
- Admin: http://127.0.0.1:8000/admin/
- Token: POST http://127.0.0.1:8000/api/token/

Demo admin login:

- Username: `staff_demo`
- Password: `Suraksha@123`

Change this password before sharing the project with anyone.

## 3. Postman

Import `postman/Suraksha_Vaccination_Centre.postman_collection.json`.

Set the collection variable `base_url` to `http://127.0.0.1:8000`.
Run requests Q1 to Q11 in order. Q9 gets and saves the token automatically.
The collection contains the required public tests and admin tests.

## 4. Important API routes

| Method | URL | Access |
|---|---|---|
| GET | `/api/v1/slots/` | Public |
| GET | `/api/v1/slots/1/` | Public |
| POST | `/api/v1/bookings/` | Public |
| GET | `/api/v1/bookings/` | Staff/admin |
| PATCH | `/api/v1/bookings/2/` | Staff/admin |
| GET | `/api/v1/summary/` | Staff/admin |
| POST | `/api/token/` | Username and password |

Booking JSON example:

```json
{
  "slot": 1,
  "name": "Aman",
  "phone": "9876543210",
  "qty": 2,
  "home": false
}
```

Cancel a booking:

```json
{
  "status": "cancelled"
}
```

## 5. PythonAnywhere free deployment (overview)

1. Create a PythonAnywhere account and upload this project.
2. Open a Bash console and go to the project folder.
3. Create and activate a virtual environment, then install packages:

```bash
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py collectstatic --noinput
```

4. In the PythonAnywhere **Web** tab, create a manual Django configuration.
5. Set the source code and working directory to the uploaded project folder.
6. Set the virtualenv path to the project's `venv`.
7. Edit the WSGI file so it points to this project's `suraksha.wsgi`:

```python
import os
import sys

project_path = "/home/YOUR_USERNAME/Suraksha_Vaccination_Centre"
if project_path not in sys.path:
    sys.path.append(project_path)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "suraksha.settings")
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

8. In Web tab, set the static files mapping:
   - URL: `/static/`
   - Directory: `/home/YOUR_USERNAME/Suraksha_Vaccination_Centre/staticfiles`
9. Set environment variables in the Web tab:
   - `SECRET_KEY` = a long random secret value
   - `DEBUG` = `False`
   - `ALLOWED_HOSTS` = `YOUR_USERNAME.pythonanywhere.com`
10. Reload the web app. Run `seed_data` on the server so the slots and staff_demo user exist there too.

Use your actual PythonAnywhere username in the paths and host name. Free account options and supported Python versions can change, so select a Python version currently offered in your account.

## 6. Pricing used in the case study

- Type 1: 900 per person.
- Type 2: first person 1500, each extra person 1200.
- Type 3: 2500 per person; 10% discount for 3 or more people.
- Home visit: add 400.

## 7. Notes

- Slot `seats_left` counts only bookings whose status is `booked`.
- Cancelling a booking changes its status; the slot's available seats increase automatically.
- Booking quantity is limited to 4 people.
- The custom exception handler formats DRF errors as `success`, `status_code`, and `errors`.
