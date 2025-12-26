from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from typing import Dict

SUPPORTED_CURRENCIES = {"KES", "GBP", "USD", "EUR", "JPY"}

# Approximate conversion rates relative to 1 unit of currency expressed in USD.
# These are static placeholder values and should be replaced with dynamic FX data in production.
_RATES_TO_USD: Dict[str, Decimal] = {
    "KES": Decimal("0.0077"),   # 1 KES ≈ 0.0077 USD
    "GBP": Decimal("1.2800"),   # 1 GBP ≈ 1.28 USD
    "USD": Decimal("1"),        # Base currency
    "EUR": Decimal("1.0900"),   # 1 EUR ≈ 1.09 USD
    "JPY": Decimal("0.0067"),   # 1 JPY ≈ 0.0067 USD
}


def convert_amount(amount: Decimal, from_currency: str, to_currency: str) -> Decimal:
    """Convert an amount between supported currencies using fixed rates."""
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in SUPPORTED_CURRENCIES:
        raise ValueError(f"Unsupported currency '{from_currency}'")
    if to_currency not in SUPPORTED_CURRENCIES:
        raise ValueError(f"Unsupported currency '{to_currency}'")

    try:
        amount_in_usd = amount * _RATES_TO_USD[from_currency]
        converted = (amount_in_usd / _RATES_TO_USD[to_currency]).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
    except (InvalidOperation, ZeroDivisionError) as exc:  # pragma: no cover - defensive guard
        raise ValueError(f"Failed to convert from {from_currency} to {to_currency}: {exc}") from exc

    return converted


LOCALE_CURRENCY_MAP: Dict[str, str] = {
    "de": "EUR",
    "en": "GBP",
    "es": "EUR",
    "fr": "EUR",
    "it": "EUR",
    "ja": "JPY",
    "sw": "KES",
}


def currency_for_locale(locale: str) -> str:
    """Resolve preferred currency for a given locale code (language)."""
    if not locale:
        return "KES"
    normalized = locale.split("-")[0].lower()
    return LOCALE_CURRENCY_MAP.get(normalized, "KES")
