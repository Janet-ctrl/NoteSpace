# NoteSpace

NoteSpace is a Django-based sticky notes web application
developed as part of the HyperionDev Software Engineering
Bootcamp.

## Features

- Create, view, edit and delete sticky notes.
- Five customisable note colours.
- Automatic creation and modification timestamps.
- Responsive user interface.
- Form validation.
- Delete confirmation.
- Persistent SQLite database.

## Technologies

- Python
- Django
- SQLite
- HTML
- CSS

## Installation

Create a virtual environment:

```powershell
python -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Apply database migrations:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
```

Start the development server:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Automated Testing

Run the test suite:

```powershell
.\.venv\Scripts\python.exe manage.py test notes -v 2
```

The application includes 24 automated tests covering:

- Model functionality: 5 tests
- Form validation: 5 tests
- CRUD views: 9 tests
- URL routing: 5 tests

All 24 automated tests passed.

## Author

Janet Erasmus

## Project Status

Version 1.0 — Development project.
