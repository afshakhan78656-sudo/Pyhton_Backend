# Venue Booker API

A beginner-friendly project containing:
- Django REST Framework API at `http://127.0.0.1:8000/api/cities/`
- Organiser API at `http://127.0.0.1:8000/api/organisers/`
- FastAPI API at `http://127.0.0.1:8001/cities`
- FastAPI interactive documentation at `http://127.0.0.1:8001/docs`

Fictional business: **VenueNest India**

## 1. Create and activate a virtual environment (Windows)

Open a terminal in this folder:

```bash
python -m venv myenv
myenv\Scripts\activate
```

## 2. Install packages

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Run Django migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## 4. Create the Django admin account

```bash
python manage.py createsuperuser
```

Enter the username, email (optional), and password when prompted.

## 5. Create the three organisers in Django admin

Start the Django server:

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` and sign in with your superuser account.

Under **Authentication and Authorization**, open **Users** and click **Add**. Create these three users (or use other usernames if you prefer):

- `asha_organiser`
- `rahul_organiser`
- `meera_organiser`

Set a password for each user. The API returns only `id` and `username`; it never returns passwords.

Open these endpoints:
- `http://127.0.0.1:8000/api/cities/`
- `http://127.0.0.1:8000/api/cities/?format=json` (raw JSON)
- `http://127.0.0.1:8000/api/organisers/`

The organisers endpoint returns the users you created. If fewer than three users exist, create the remaining users in admin.

## 6. Run the FastAPI app

Open a **second terminal** in the project root. Activate the same environment:

```bash
myenv\Scripts\activate
cd venue_fastapi
uvicorn main:app --port 8001 --reload
```

Test:
- `http://127.0.0.1:8001/cities`
- `http://127.0.0.1:8001/docs`

Stop either server with `Ctrl+C`.

## 7. GitHub: create a new repository and push this project

First create an empty repository on GitHub named `venue_booker_api`. Do not add a README or license on GitHub because this project already contains a README.

Then, from this project's root folder:

```bash
git init
git add .
git commit -m "Create Venue Booker Django and FastAPI project"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/venue_booker_api.git
git push -u origin main
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username. The `myenv` virtual environment is excluded by `.gitignore`.

**No hosting is used.** Both servers run locally on your laptop only.

## Assignment notes

### Question 1
`venues/views.py` contains `CityListView`, an `APIView` returning six Indian cities with `name`, `state`, and `venue_count` using DRF's `Response`.

### Question 2
`venues/serializers.py` defines `CitySerializer` as a plain `serializers.Serializer`. `CityListView` uses `CitySerializer(cities, many=True).data`.

### Question 3
`OrganiserSerializer` is implemented as a `ModelSerializer` for Django's built-in `User` model with exactly `fields = ['id', 'username']`. This is the final version requested in the question. The README shows how to create the three users through Django admin. The earlier plain-Serializer version is included as a commented learning example in `venues/serializers.py`.

### Question 4
`venue_fastapi/main.py` contains the FastAPI app and `GET /cities`. Run it with `uvicorn main:app --port 8001 --reload` from inside `venue_fastapi`.
