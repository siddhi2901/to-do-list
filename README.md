# Django Task Management App

A beginner-friendly task management (to-do list) web application built with Django and SQLite.

## Features

- Create, view, update, and delete tasks
- Mark tasks as complete or pending
- Bootstrap 5 based user interface
- Success messages after important actions
- Incomplete tasks shown before completed tasks

## Tech Stack

- Python 3.x
- Django
- SQLite
- Bootstrap 5 via CDN

## Project Structure

- `todo_project/` contains project-level settings and URL configuration
- `tasks/` contains the app logic for task models, forms, views, and URLs
- `templates/` stores reusable HTML templates
- `static/` stores custom CSS

## Local Setup

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
```

4. Start the development server:

```powershell
python manage.py runserver
```

5. Open the app in your browser:

- `http://127.0.0.1:8000/`

## Notes

- The project currently includes Phase 1 of the roadmap only.
- SQLite is used by default, so no external database setup is required.
