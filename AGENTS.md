# AGENTS.md

This file provides instructions and conventions for AI agents working on the Lion Fix Service SPA project.

## Project Structure

- `lionfix_service/`: The root directory of the Django project.
  - `lionfix_service/`: The main Django project configuration directory.
  - `workshop/`: A Django app for the core workshop management functionality.
  - `manage.py`: The Django management script.
- `.gitignore`: Specifies files and directories to be ignored by Git.

## Development Environment

The project uses a Python virtual environment to manage dependencies.

**IMPORTANT NOTE ON VIRTUAL ENVIRONMENTS:** The development sandbox for agents may not persist the virtual environment (`venv`) directory between tool executions. If you encounter issues where the `venv` seems to disappear, you must recreate the environment and reinstall the dependencies within the same `run_in_bash_session` call.

### Setup and Running Commands

A typical command execution that ensures the environment is ready looks like this:

```bash
python3 -m venv venv && \
venv/bin/pip install -r requirements.txt && \
venv/bin/python lionfix_service/manage.py <your_command>
```

Replace `<your_command>` with the Django management command you want to run (e.g., `runserver`, `makemigrations`, `migrate`, `test`).

### Creating a `requirements.txt`

The project should have a `requirements.txt` file to ensure consistent dependencies. If it's missing, you can create it:

```bash
# First, ensure dependencies are installed in a fresh venv
python3 -m venv venv && venv/bin/pip install django djangorestframework

# Then, generate requirements.txt
venv/bin/pip freeze > requirements.txt
```

## Database

The project is configured to use PostgreSQL. The database connection is configured in `lionfix_service/settings.py` using the `dj-database-url` package and a `DATABASE_URL` environment variable.

For local development, the system defaults to `postgres://user:password@localhost:5432/lionfix_service`. You may need to have a local PostgreSQL server running and create this database and user.

## Running the Development Server

To run the Django development server, you will need a running PostgreSQL instance that matches the configuration.

```bash
python3 -m venv venv && \
venv/bin/pip install -r requirements.txt && \
venv/bin/python lionfix_service/manage.py runserver 0.0.0.0:8000
```

## API Endpoints

The API is being developed using Django REST Framework. The main endpoints are available under the `/api/` prefix.

- `/api/clients/`
- `/api/vehicles/`
- `/api/work-orders/`

## Coding Conventions

- Follow PEP 8 for Python code.
- Use verbose names for variables and functions.
- Write docstrings for all modules, classes, and functions.
