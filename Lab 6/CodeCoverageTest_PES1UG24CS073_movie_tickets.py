
import pytest
from movie_tickets import ticket_price, group_discount, snack_combo


# TICKET PRICE TESTS

def test_regular_afternoon():
    assert ticket_price("regular", 25, 15, False) == 150


def test_morning_discount():
    assert ticket_price("regular", 25, 10, False) == 100


def test_evening_extra_charge():
    assert ticket_price("premium", 25, 19, False) == 280


def test_weekend_charge():
    assert ticket_price("regular", 25, 15, True) == 190


def test_free_ticket_for_infant():
    assert ticket_price("regular", 2, 15, False) == 0


def test_senior_citizen_discount():
    assert ticket_price("regular", 65, 15, False) == 75


def test_unknown_seat():
    with pytest.raises(ValueError, match="unknown seat"):
        ticket_price("luxury", 25, 15, False)


def test_invalid_show_time():
    with pytest.raises(ValueError, match="invalid show time"):
        ticket_price("regular", 25, 25, False)


# GROUP DISCOUNT TESTS

def test_no_tickets():
    with pytest.raises(ValueError, match="no tickets"):
        group_discount(0, False)


def test_large_student_group():
    assert group_discount(12, True) == 20


def test_medium_group():
    assert group_discount(6, False) == 10


def test_small_group():
    assert group_discount(2, False) == 0


# SNACK COMBO TESTS

def test_small_snack_with_coupon():
    assert snack_combo("small", True) == 70


def test_medium_snack_without_coupon():
    assert snack_combo("medium", False) == 180


def test_large_snack_with_coupon():
    assert snack_combo("large", True) == 200
