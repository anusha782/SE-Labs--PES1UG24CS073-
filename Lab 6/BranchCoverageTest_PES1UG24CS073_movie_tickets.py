
import pytest
from movie_tickets import ticket_price, group_discount, snack_combo


# TICKET PRICE BRANCH TESTS

def test_invalid_seat():
    with pytest.raises(ValueError):
        ticket_price("invalid", 25, 15, False)


def test_valid_seat():
    assert ticket_price("premium", 25, 15, False) == 250


def test_negative_show_hour():
    with pytest.raises(ValueError):
        ticket_price("regular", 25, -1, False)


def test_show_hour_above_23():
    with pytest.raises(ValueError):
        ticket_price("regular", 25, 24, False)


def test_morning_show():
    assert ticket_price("regular", 25, 10, False) == 100


def test_afternoon_show():
    assert ticket_price("regular", 25, 15, False) == 150


def test_evening_show():
    assert ticket_price("regular", 25, 18, False) == 180


def test_weekday():
    assert ticket_price("regular", 25, 15, False) == 150


def test_weekend():
    assert ticket_price("regular", 25, 15, True) == 190


def test_infant():
    assert ticket_price("regular", 2, 15, False) == 0


def test_child():
    assert ticket_price("regular", 12, 15, False) == 75


def test_adult():
    assert ticket_price("regular", 30, 15, False) == 150


def test_senior():
    assert ticket_price("regular", 60, 15, False) == 75


# GROUP DISCOUNT BRANCH TESTS

def test_zero_tickets():
    with pytest.raises(ValueError):
        group_discount(0, False)


def test_one_ticket():
    assert group_discount(1, False) == 0


def test_five_tickets():
    assert group_discount(5, False) == 10


def test_ten_tickets():
    assert group_discount(10, False) == 15


def test_student_group_with_discount():
    assert group_discount(5, True) == 15


def test_non_student_group():
    assert group_discount(5, False) == 10


def test_student_group_without_discount():
    assert group_discount(2, True) == 0


# SNACK COMBO BRANCH TESTS

def test_small_snack():
    assert snack_combo("small", False) == 120


def test_medium_snack():
    assert snack_combo("medium", False) == 180


def test_large_snack():
    assert snack_combo("large", False) == 250


def test_snack_with_coupon():
    assert snack_combo("small", True) == 70


def test_snack_without_coupon():
    assert snack_combo("small", False) == 120
