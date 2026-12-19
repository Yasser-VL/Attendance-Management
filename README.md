# NTIC Présence: Attendance Management Platform

A Django web application for managing attendance at a university department. It provides role-based accounts for **students**, **teachers** and **heads of department**, each with its own landing area, on top of a polished AdminLTE interface.

> **Status:** in active development. Account management, role routing and access control are implemented and tested; attendance tracking is the next milestone.

## Features

- Custom user model with three roles (student, teacher, head of department) and extra profile fields (phone, birthday).
- Student profiles by academic level (L1 to M2) and teacher profiles by grade.
- Login that routes each user to the page for their role, plus self-service registration.
- REST endpoints for listing and retrieving users, built with Django REST Framework.
- Admin back office styled with Jazzmin.

## Tech stack

Python · Django · Django REST Framework · MySQL · Jazzmin · AdminLTE

## Getting started

Prerequisites: Python 3.10+. MySQL is optional; SQLite works out of the box for local development.

```bash
git clone https://github.com/Yasser-VL/attendance-management-system.git
cd attendance-management-system

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env               # defaults to SQLite and debug mode
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000>. The admin is at `/admin/`.

New accounts start with no role. Sign in to the admin as the superuser and tick *student*, *teacher* or *head of department* on the account before that user can sign in.

### Using MySQL

```bash
pip install -r requirements-mysql.txt
mysql -u root -p -e "CREATE DATABASE presence CHARACTER SET utf8mb4;"
```

Then set `DB_ENGINE=mysql` and the `DB_*` values in `.env`.

### Configuration

All settings come from environment variables (see `.env.example`). `DJANGO_SECRET_KEY` is required unless `DJANGO_DEBUG=1`, so the app refuses to start in production without a real key.

### Tests

```bash
DB_ENGINE=sqlite DJANGO_DEBUG=1 python manage.py test
```

The suite covers login routing per role, registration (including that roles cannot be self-assigned), role-page access control and the API's permission rules. It runs on every push through GitHub Actions.

## Routes

| Path | Purpose |
|---|---|
| `/` | Login |
| `/register/` | Registration |
| `/student/`, `/teacher/`, `/headdep/` | Role-specific pages |
| `/users/` | User API: list (administrators only) |
| `/users/<id>/` | User API: one user (administrators, or the user themselves) |
| `/logout/` | Sign out |
| `/admin/` | Admin back office |

## Project structure

```
presenceproject/   project settings and URL configuration
useraccount/       custom user model, forms, views, API serializers
template/          login and registration templates
staticfiles/       AdminLTE and icon assets
.github/workflows/ CI pipeline
```

## Roadmap

- Sessions and attendance records per course
- Attendance reports for teachers and the head of department

## Author

Yasser Boulkhodra · [GitHub](https://github.com/Yasser-VL)
