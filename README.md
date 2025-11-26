# Django TODO App with UV

A simple, robust TODO list application built with Django and managed by [uv](https://github.com/astral-sh/uv).

## Features
- Create, Read, Update, and Delete (CRUD) tasks.
- Mark tasks as resolved/unresolved.
- Assign due dates.
- Clean Bootstrap UI.
- Fast environment management with `uv`.

## Installation & Setup

### 1. Clone the repository
```bash
git clone git@github.com:MarcioConstancio/django-todo-list.git
cd django-todo
```

### 2. Install Dependencies
Ensure you have `uv` installed. If not, see [uv documentation](https://github.com/astral-sh/uv).

Sync the environment (this creates the `.venv` and installs Django automatically based on `uv.lock`):

```bash
uv sync
```

### 3. Activate Environment
```bash
# macOS/Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 4. Database Setup
Initialize the SQLite database:
```bash
python manage.py migrate
```

### 5. Run the Application
```bash
python manage.py runserver
```

Access the app at `http://127.0.0.1:8000`.

## Development Commands

- **Add a package:** `uv add <package_name>`
- **Run a command without activating:** `uv run python manage.py test`
```