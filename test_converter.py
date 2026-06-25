"""
Tests for converter.py

Run locally with:  pytest
This is exactly what our CI/CD pipeline will run automatically on GitHub.
"""

import pytest
from converter import convert


def test_usd_to_eur():
    """The example from the project brief: $10 USD -> EUR at 0.90 rate -> €9.00"""
    assert convert(10, "USD", "EUR") == 9.00


def test_same_currency():
    """Converting a currency to itself should return the same amount."""
    assert convert(50, "USD", "USD") == 50.00


def test_eur_to_usd():
    """Reverse conversion should also work correctly."""
    # 9 EUR -> USD: 9 / 0.90 = 10.0
    assert convert(9, "EUR", "USD") == 10.00


def test_case_insensitive_currency_codes():
    """Lowercase input should still work (we .upper() internally)."""
    assert convert(10, "usd", "eur") == 9.00


def test_invalid_currency_raises_error():
    """Unsupported currency codes should raise a ValueError."""
    with pytest.raises(ValueError):
        convert(10, "USD", "XYZ")


def test_negative_amount_raises_error():
    """Negative amounts don't make sense for a currency conversion."""
    with pytest.raises(ValueError):
        convert(-5, "USD", "EUR")