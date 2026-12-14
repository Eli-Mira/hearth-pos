# Hearth POS

Hearth POS is a Windows desktop point-of-sale application for restaurant service. It includes staff PIN login with Argon2 hashing and failed-attempt lockout, a table and floor-plan view, dine-in, takeaway and delivery order flows, split checkout, a kitchen display screen, and a manager view.

## Stack

- Python 3.11+
- PySide6 for the desktop interface
- SQLite with SQLAlchemy 2.0 and Alembic migrations
- argon2-cffi for staff PIN hashing
- python-escpos for receipt and kitchen printers

Override the database path with `HEARTH_DB_PATH` and lockout duration with `HEARTH_LOCKOUT_SECONDS`.

## Local setup

From the repository root on Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python main.py
```

Running `python main.py` initializes the SQLite database, seeds default staff and menu records if empty, and opens the desktop POS window.

## Testing

```powershell
pytest -v
```

## Repository structure

- `main.py` — desktop application entry point
- `config.py` — environment and persisted JSON settings
- `db/` — SQLAlchemy engine, ORM models, and repositories
- `services/` — authentication, Decimal money math, menu, orders, payments, shifts, and audit logging
- `ui/` — PySide6 window, screens, widgets, and stylesheet
- `hardware/` — ESC/POS and mock printer adapters
- `alembic/` — database schema migrations
- `tests/` — unit and database integration tests
