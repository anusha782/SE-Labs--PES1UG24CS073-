
def ticket_price(age):
    if not isinstance(age, int) or isinstance(age, bool) or age < 0:
        raise ValueError("Age must be a non-negative integer")

    if age < 13:
        return 8
    else:
        return 12


def group_discount(num_tickets):
    if not isinstance(num_tickets, int) or isinstance(num_tickets, bool) or num_tickets < 0:
        raise ValueError("Number of tickets must be a non-negative integer")

    total = num_tickets * 12

    if num_tickets >= 4:
        total = total * 0.90

    return total


def snack_combo(snack, quantity):
    prices = {
        "popcorn": 5,
        "drink": 3
    }

    if snack not in prices:
        raise ValueError("Invalid snack")

    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 0:
        raise ValueError("Quantity must be a non-negative integer")

    return prices[snack] * quantity
