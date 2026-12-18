# NTIC Présence: Attendance Management Platform

A Django web application for managing attendance at a university department. It provides role-based accounts for **students**, **teachers** and **heads of department**, each with its own landing area, on top of a polished AdminLTE interface.

> **Status:** in active development. Account management and role routing are implemented; attendance tracking is the next milestone.

## Features

- Custom user model with three roles (student, teacher, head of department) and extra profile fields (phone, birthday).
- Student profiles by academic level (L1 to M2) and teacher profiles by grade.
- Login that routes each user to the page for their role, plus self-service registration.
- REST endpoints for listing and retrieving users, built with Django REST Framework.
- Admin back office styled with Jazzmin.

## Tech stack

Python · Django · Django REST Framework · MySQL · Jazzmin · AdminLTE

## Getting started

Prerequisites: Python 3.10+ and a running MySQL server.

```bash
git clone https://github.com/Yasser-VL/Ntic-Present.git
cd Ntic-Present

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install django djangorestframework django-jazzmin mysqlclient

# create the database
mysql -u root -p -e "CREATE DATABASE presence CHARACTER SET utf8mb4;"

python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000>. The admin is at `/admin/`.

Database credentials are defined in `presenceproject/settings.py` and match a local development setup. Change them to suit your machine.

## Routes

| Path | Purpose |
|---|---|
| `/` | Login |
| `/register/` | Registration |
| `/student/`, `/teacher/`, `/headdep/` | Role-specific pages |
| `/users/`, `/users/<id>/` | User API |
| `/admin/` | Admin back office |

## Project structure

```
presenceproject/   project settings and URL configuration
useraccount/       custom user model, forms, views, API serializers
template/          login and registration templates
staticfiles/       AdminLTE and icon assets
```

## Roadmap

- Sessions and attendance records per course
- Attendance reports for teachers and the head of department
- Move secrets and database settings to environment variables
- Automated tests

## Author

Yasser Boulkhodra · [GitHub](https://github.com/Yasser-VL)
