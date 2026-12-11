# TaskFlow

A workflow-driven task tracker built with **Django** and **Django REST Framework**, designed with **Clean Architecture** and tactical **DDD** principles.

## Architecture

The project separates core business logic from framework and database details. Dependencies point strictly inward:

- `src/taskflow/domain/` — Pure Python domain layer: Entities, Value Objects, Domain Events, Exceptions, and Repository interfaces. No Django dependencies.
- `src/taskflow/application/` — Use Cases / Service Layer and DTOs. This package is currently a placeholder; the implemented use cases have not been added yet.
- `src/taskflow/infrastructure/` — Django ORM models, migrations, and concrete Repository implementations.
- `src/taskflow/interfaces/` — HTTP API package. The DRF schemas and views are currently placeholders, and no API routes are registered in `config/urls.py`; `/admin/` is the only configured URL.

## Tech Stack

- Python 3.12+
- Django & Django REST Framework
- Pytest & pytest-django

## Local Setup

1. Clone the repository and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Linux/macOS
   # .venv\Scripts\activate         # Windows
   ```

2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

3. Run system check and migrations:
   ```bash
   python manage.py check
   python manage.py migrate
   ```

4. Run tests:
   ```bash
   python -m pytest
   ```
