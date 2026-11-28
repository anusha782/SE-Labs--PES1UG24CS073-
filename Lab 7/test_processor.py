
import pytest
from hypothesis import given, strategies as st

from processor import ticket_price, group_discount, snack_combo


# Test 1: Negative age should be rejected
@given(age=st.integers(max_value=-1))
def test_ticket_price_negative_age(age):
    with pytest.raises(ValueError):
        ticket_price(age)


# Test 2: Negative ticket count should be rejected
@given(num_tickets=st.integers(max_value=-1))
def test_group_discount_negative_tickets(num_tickets):
    with pytest.raises(ValueError):
        group_discount(num_tickets)


# Test 3: Invalid snack names should be rejected
@given(snack=st.text().filter(
    lambda s: s not in ["popcorn", "drink"]
))
def test_snack_combo_invalid_name(snack):
    with pytest.raises(ValueError):
        snack_combo(snack, 1)


# Test 4: Negative quantity should be rejected
@given(quantity=st.integers(max_value=-1))
def test_snack_combo_negative_quantity(quantity):
    with pytest.raises(ValueError):
        snack_combo("popcorn", quantity)

# Test 5: Valid ages should return correct ticket prices
@given(age=st.integers(min_value=0, max_value=120))
def test_ticket_price_valid_age(age):
    expected = 8 if age < 13 else 12
    assert ticket_price(age) == expected


# Test 6: Valid ticket counts should calculate correct totals
@given(num_tickets=st.integers(min_value=0, max_value=100))
def test_group_discount_valid_tickets(num_tickets):
    expected = num_tickets * 12
    if num_tickets >= 4:
        expected *= 0.90

    assert group_discount(num_tickets) == pytest.approx(expected)


# Test 7: Valid snacks and quantities should calculate correctly
@given(
    snack=st.sampled_from(["popcorn", "drink"]),
    quantity=st.integers(min_value=0, max_value=100)
)
def test_snack_combo_valid_inputs(snack, quantity):
    prices = {"popcorn": 5, "drink": 3}
    assert snack_combo(snack, quantity) == prices[snack] * quantity

