
"""Promo-code pricing."""

from datetime import date


class PromoError(ValueError):
    """Raised when a promo code cannot be applied."""


def _apply_percentage_discount(subtotal_cents: int, percentage: int) -> int:
    """Apply a percentage discount, rounding down to a whole cent."""
    discount = subtotal_cents * percentage // 100
    return subtotal_cents - discount


def apply_promo(subtotal_cents: int, code: str, today: date) -> int:
    code = code.strip().upper()

    if code == "SAVE10":
        return _apply_percentage_discount(subtotal_cents, 10)

    if code == "FLAT5":
        if subtotal_cents < 2000:
            raise PromoError("Subtotal too low")

        return max(0, subtotal_cents - 500)

    if code == "WELCOME":
        if today > date(2026, 12, 31):
            raise PromoError("Promo expired")

        return _apply_percentage_discount(subtotal_cents, 15)

    raise PromoError("Unknown promo code")
