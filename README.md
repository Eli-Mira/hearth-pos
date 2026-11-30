# Hearth POS

**Restaurant POS desktop app** — PySide6 + SQLAlchemy. Offline-first, multi-terminal, kitchen display, Arabic/English RTL. Built for real restaurants, not demos.

---

## What this actually does

A complete restaurant point-of-sale system that runs on Windows. Tables, orders, modifiers, splits, discounts, kitchen tickets, receipts, end-of-day reports — all offline-first with SQLite, syncs to PostgreSQL when online. Kitchen display shows tickets in real-time with bump-to-clear. Receipts print via ESC/POS (Arabic RTL supported). Staff log in with PINs, roles control what they can do.

Built because restaurant software is either expensive SaaS or ancient Windows apps from 2005. This is neither.

---

## Architecture

![Hearth POS Architecture](docs/architecture.html)

<details>
<summary>Open architecture diagram (opens in browser)</summary>

[View full interactive diagram →](docs/architecture.html)

</details>

---

## Quick Start (From Source)

```bat
run_pos.bat
```

First run: initializes SQLite, seeds starter staff (admin PIN `1234`, cashier PIN `0000`) and sample menu. Idempotent — safe to re-run.

---

## Build Windows Executable

```bat
# From project root, with .venv activated
scripts\build_windows.bat
```

Output: `dist\HearthPOS\HearthPOS.exe` — keeps data directory beside the exe when packaged.

---

## Features

| Area | What you get |
|---|---|
| **Order Entry** | Table grid, category tabs, item buttons, modifiers, discounts, split bill |
| **Kitchen Display (KDS)** | Real-time tickets, color-coded by station, bump screen, sound alerts |
| **Payments** | Cash, card, split payments, change calculation, tax (Decimal arithmetic) |
| **Receipts** | ESC/POS printing, Arabic RTL, code page 864, header/items/totals/footer |
| **Staff** | PIN login, roles (admin/cashier/manager), session management, auto-lock |
| **Reports** | Z-report (end of day), X-report (mid-shift), product mix, staff sales, hourly breakdown |
| **Offline-first** | SQLite local, auto-sync to PostgreSQL when online |
| **I18n** | Arabic / English, RTL layout, dynamic switch at runtime |

---

## Project Structure

```
hearth-pos/
├── main.py                    # Entry point — QApplication + MainWindow
├── config.py                  # DB URL, printer settings, tax rate, window state
├── i18n.py                    # Arabic/English, RTL, dynamic switch, Qt Linguist
├── run_pos.bat                # One-command run from source
├── seed.py                    # Idempotent starter data (staff + menu)
├── release.py                 # Build helpers
├── db/
│   ├── engine.py              # SQLite / PostgreSQL, Alembic, pool config
│   ├── models.py              # Staff, Category, Item, Modifier, Order, Payment, SplitShare, AuditLog, Shift, Table, Settings
│   └── repositories.py        # StaffRepo, CategoryRepo, ItemRepo, OrderRepo, PaymentRepo, AuditRepo, TableRepo, ShiftRepo, SettingsRepo
├── hardware/
│   ├── escpos.py              # Real ESC/POS printer (USB/Serial/Network)
│   ├── fake.py                # FakePrinter for dev/testing — captures to log
│   └── interfaces.py          # AbstractPrinter protocol — swap implementations
├── services/
│   ├── auth.py                # PIN login, roles, session management
│   ├── menu.py                # Categories, items, modifiers, pricing
│   ├── money.py               # Decimal arithmetic, tax, split, change
│   └── audit.py               # Full action log
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/              # 4 migrations: initial + payment tendered + shift cash + split sessions
├── scripts/
│   └── build_windows.bat      # PyInstaller build
├── pyproject.toml
├── LICENSE
└── README.md
```

---

## Verification

```bat
# Run tests (offscreen mode for CI)
set QT_QPA_PLATFORM=offscreen
.venv\Scripts\python.exe -m pytest -q
```

Tests cover: models, repositories, services (auth, menu, money), audit, migrations.

---

## Default Credentials (After First Run)

| Role | PIN | Permissions |
|---|---|---|
| **Admin** | `1234` | Full access: staff, menu, reports, settings |
| **Cashier** | `0000` | Orders, payments, KDS view |
| **Manager** | `1111` | Orders, payments, reports, staff view |

Change PINs on first login — stored as bcrypt hashes.

---

## License

MIT License — see [LICENSE](LICENSE)

---

*Egypt (UTC+3) • Python 3.11+ • PySide6 • SQLAlchemy • SQLite/PostgreSQL • ESC/POS • Built on Mira (ASUS TUF A16)*