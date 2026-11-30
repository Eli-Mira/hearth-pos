# Money service tests - critical POS path
from __future__ import annotations

from decimal import Decimal

import pytest

from app.services.money import (
    ZERO,
    add,
    calculate_change,
    calculate_split,
    calculate_tax,
    decompose_tax_inclusive,
    divide,
    format_money,
    multiply,
    quantize,
    subtract,
)


class TestQuantize:
    def test_quantize_rounds_to_cents(self):
        assert quantize(Decimal("10.999")) == Decimal("11.00")
        assert quantize(Decimal("10.994")) == Decimal("10.99")
        assert quantize(Decimal("10.995")) == Decimal("11.00")

    def test_quantize_preserves_exact_cents(self):
        assert quantize(Decimal("10.50")) == Decimal("10.50")
        assert quantize(Decimal("0.00")) == Decimal("0.00")


class TestAdd:
    def test_add_multiple_amounts(self):
        result = add(Decimal("10.00"), Decimal("5.50"), Decimal("2.25"))
        assert result == Decimal("17.75")

    def test_add_returns_zero_for_empty(self):
        assert add() == ZERO

    def test_add_quantizes_final_result(self):
        result = add(Decimal("10.001"), Decimal("0.001"))
        assert result == Decimal("10.00")


class TestSubtract:
    def test_subtract_basic(self):
        assert subtract(Decimal("10.00"), Decimal("3.50")) == Decimal("6.50")

    def test_subtract_quantizes_both_inputs(self):
        result = subtract(Decimal("10.009"), Decimal("0.009"))
        assert result == Decimal("10.00")


class TestMultiply:
    def test_multiply_by_int(self):
        assert multiply(Decimal("10.00"), 3) == Decimal("30.00")

    def test_multiply_by_decimal(self):
        assert multiply(Decimal("10.00"), Decimal("1.5")) == Decimal("15.00")

    def test_multiply_quantizes_inputs(self):
        result = multiply(Decimal("10.009"), Decimal("2.009"))
        assert result == Decimal("20.12")


class TestDivide:
    def test_divide_by_int(self):
        assert divide(Decimal("10.00"), 2) == Decimal("5.00")

    def test_divide_by_decimal(self):
        assert divide(Decimal("10.00"), Decimal("2.5")) == Decimal("4.00")


class TestCalculateTax:
    def test_calculate_tax_bps(self):
        tax = calculate_tax(Decimal("100.00"), 1000)
        assert tax == Decimal("10.00")

    def test_calculate_tax_zero_rate(self):
        tax = calculate_tax(Decimal("100.00"), 0)
        assert tax == ZERO

    def test_calculate_tax_rounds(self):
        tax = calculate_tax(Decimal("10.00"), 1350)
        assert tax == Decimal("1.35")


class TestDecomposeTaxInclusive:
    def test_decompose_10_percent(self):
        base, tax = decompose_tax_inclusive(Decimal("11.00"), 1000)
        assert base == Decimal("10.00")
        assert tax == Decimal("1.00")

    def test_decompose_zero_rate(self):
        base, tax = decompose_tax_inclusive(Decimal("10.00"), 0)
        assert base == Decimal("10.00")
        assert tax == ZERO


class TestCalculateSplit:
    def test_split_even(self):
        splits = calculate_split(Decimal("30.00"), 3)
        assert splits == [Decimal("10.00"), Decimal("10.00"), Decimal("10.00")]

    def test_split_remainder_to_last(self):
        splits = calculate_split(Decimal("10.00"), 3)
        assert splits == [Decimal("3.33"), Decimal("3.33"), Decimal("3.34")]

    def test_split_single_way(self):
        splits = calculate_split(Decimal("25.50"), 1)
        assert splits == [Decimal("25.50")]

    def test_split_ways_must_be_positive(self):
        with pytest.raises(ValueError):
            calculate_split(Decimal("10.00"), 0)
        with pytest.raises(ValueError):
            calculate_split(Decimal("10.00"), -1)


class TestCalculateChange:
    def test_change_positive(self):
        assert calculate_change(Decimal("20.00"), Decimal("15.50")) == Decimal("4.50")

    def test_change_exact(self):
        assert calculate_change(Decimal("15.00"), Decimal("15.00")) == ZERO

    def test_change_never_negative(self):
        assert calculate_change(Decimal("10.00"), Decimal("20.00")) == ZERO


class TestFormatMoney:
    def test_format_basic(self):
        assert format_money(Decimal("10.5")) == "10.50"
        assert format_money(Decimal("10")) == "10.00"
        assert format_money(Decimal("0.00")) == "0.00"

    def test_format_quantizes(self):
        assert format_money(Decimal("10.999")) == "11.00"
        assert format_money(Decimal("10.001")) == "10.00"
