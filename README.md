# TaskFlow

A workflow-driven task tracker built with **Django** and **Django REST Framework**, designed with **Clean Architecture** and tactical **DDD** principles.

## Architecture

The project separates core business logic from framework and database details. Dependencies point strictly inward:

- `src/taskflow/domain/` — Pure Python domain layer: Entities, Value Objects, Domain Events, Exceptions, and Repository interfaces. No Django dependencies.
- `src/taskflow/application/` — Use Cases / Service Layer, DTOs, and Command/Query separation (lightweight CQRS).
- `src/taskflow/infrastructure/` — Django ORM models, migrations, and concrete Repository implementations.
- `src/taskflow/interfaces/` — Thin HTTP API layer (DRF views, serializers, URLs).

## Tech Stack

- Python 3.11+
- Django & Django REST Framework
- Pytest & pytest-django

## Local Setup

1. Clone the repository and activate the virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   
2. Install dependencies:
    ```bash
    pip install -r requirements.txt

3. Run system check and migrations:

    ```bash
    python manage.py check
    python manage.py migrate

4. Run tests:

    ```bash
    pytest