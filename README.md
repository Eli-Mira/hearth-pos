# Hearth POS

Hearth POS is a Windows desktop point-of-sale application for restaurant service. The tracked interface includes staff PIN login, a table and floor-plan view, dine-in, takeaway and delivery order flows, checkout, a kitchen screen, and a manager view. Startup code initializes the local database and calls the seed routine.

## Stack

- Python 3.11 or newer
- PySide6 for the desktop interface
- SQLite by default, with SQLAlchemy and Alembic for database access and migrations
- argon2-cffi for PIN hashing and python-escpos for receipt printer support

The database path can be set with `HEARTH_DB_PATH`.

## Local setup

From the repository root on Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

The intended source entry point is `main.py`. There is a source-layout mismatch in the current branch: `main.py` imports the `app.*` package, and `pyproject.toml` points the console command at `app.main:main`, but this branch tracks `db/`, `services/`, and `ui/` at the repository root and has no `app/` package. As a result, startup is not verified for a clean checkout and the package layout needs correction before the launch command can work. Application code was not changed as part of this README update.

## Repository structure

- `main.py` — desktop application entry point
- `db/` — database engine, models, and repositories
- `services/` — authentication, menu, orders, payments, shifts, and audit logic
- `ui/` — application window, screens, widgets, and theme
- `hardware/` — receipt-printer interfaces and implementations
- `alembic/` and `alembic.ini` — database migration configuration
- `config.py` — local application settings