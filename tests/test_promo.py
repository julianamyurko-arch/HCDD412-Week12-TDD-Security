"""Your TDD workspace. The first test is deliberately RED -- that is step one."""
import pytest

from datetime import date

from tdd_lab.promo import apply_promo, PromoError

TODAY = date(2026, 11, 9)


def test_save10_takes_ten_percent_off():
    assert apply_promo(10_000, "SAVE10", TODAY) == 9_000

def test_save10_rounds_down():
    assert apply_promo(1005, "SAVE10", TODAY) == 905

def test_flat5_boundary_qualifies():
    assert apply_promo(2000, "FLAT5", TODAY) == 1500

def test_flat5_boundary_fails():
    with pytest.raises(PromoError):
        apply_promo(1999, "FLAT5", TODAY)

def test_welcome_expiry_boundary():
    assert apply_promo(
        10000,
        "WELCOME",
        date(2026, 12, 31)
    ) == 8500

def test_welcome_expired():
    with pytest.raises(PromoError):
        apply_promo(
            10000,
            "WELCOME",
            date(2027, 1, 1)
        )

def test_code_case_and_whitespace():
    assert apply_promo(
        10000,
        " save10 ",
        TODAY
    ) == 9000

def test_unknown_code():
    with pytest.raises(PromoError):
        apply_promo(
            10000,
            "BADCODE",
            TODAY
        )

def test_total_never_negative():
    assert apply_promo(
        2000,
        "FLAT5",
        TODAY
    ) >= 0
# Next: write a failing test for the next rule, make it pass, refactor. Repeat.
# Think edge cases: rounding, case/whitespace, minimums, expiry date boundary,
# unknown code, and a total that would otherwise go negative.
