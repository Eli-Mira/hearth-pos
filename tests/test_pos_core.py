"""Core deterministic tests for Hearth POS money math, auth, DB seeding, and settings."""
from __future__ import annotations

from decimal import Decimal

import pytest

from config import Settings
from db import engine as db_engine
from db.models import MenuItem, StaffUser
from seed import create_seed_data
from services.auth import AuthError, AuthService
from services.money import (
    ZERO,
    add,
    calculate_change,
    calculate_split,
    calculate_tax,
    decompose_tax_inclusive,
    format_money,
    multiply,
    quantize,
    subtract,
)


def test_money_arithmetic_and_rounding():
    assert quantize(Decimal("12.345")) == Decimal("12.35")
    assert add(Decimal("10.10"), Decimal("2.45"), Decimal("0.05")) == Decimal("12.60")
    assert subtract(Decimal("20.00"), Decimal("7.35")) == Decimal("12.65")
    assert multiply(Decimal("4.50"), 3) == Decimal("13.50")
    assert calculate_tax(Decimal("100.00"), 1400) == Decimal("14.00")
    base, tax = decompose_tax_inclusive(Decimal("110.00"), 1000)
    assert base + tax == Decimal("110.00")
    assert calculate_change(Decimal("50.00"), Decimal("37.25")) == Decimal("12.75")
    assert calculate_change(Decimal("10.00"), Decimal("25.00")) == ZERO
    assert format_money(Decimal("9.5")) == "9.50"


def test_split_preserves_exact_penny_total():
    parts = calculate_split(Decimal("100.00"), 3)
    assert len(parts) == 3
    assert sum(parts, ZERO) == Decimal("100.00")
    with pytest.raises(ValueError):
        calculate_split(Decimal("10.00"), 0)


def test_settings_save_and_reload(tmp_path):
    cfg_file = tmp_path / "hearth_config.json"
    s = Settings(theme="light", touch_mode=False)
    s.save(cfg_file)
    reloaded = Settings.load(cfg_file)
    assert reloaded.theme == "light"
    assert reloaded.touch_mode is False
    assert reloaded.database_url.startswith("sqlite:///")


def test_db_init_seed_idempotent_and_pin_auth(tmp_path, monkeypatch):
    db_file = tmp_path / "test_pos.db"
    monkeypatch.setattr(db_engine, "_engine", None)
    monkeypatch.setattr(db_engine, "_session_factory", None)
    monkeypatch.setattr(
        db_engine,
        "settings",
        Settings(database_path=db_file),
    )

    db_engine.init_db()
    create_seed_data()
    # Calling seed twice must stay idempotent
    create_seed_data()

    with db_engine.session_scope() as session:
        staff_count = session.query(StaffUser).count()
        menu_count = session.query(MenuItem).count()
        assert staff_count >= 1
        assert menu_count >= 1

    auth = AuthService()
    hashed = auth.hash_pin("1234")
    assert auth.verify_pin("1234", hashed) is True
    assert auth.verify_pin("9999", hashed) is False
    assert auth.authenticate("12") is None

    # Trigger lockout after MAX_FAILED_ATTEMPTS wrong PINs
    locked = False
    for _ in range(6):
        try:
            auth.authenticate("0000")
        except AuthError as exc:
            assert "locked" in str(exc).lower()
            locked = True
            break
    assert locked is True

    db_engine.get_engine().dispose()
