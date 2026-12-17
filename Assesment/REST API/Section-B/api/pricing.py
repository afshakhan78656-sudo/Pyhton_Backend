from decimal import Decimal

def calculate_amount(slot_type, qty, home):
    """Simple case-study pricing rules."""
    if slot_type == 1:
        amount = Decimal("900") * qty
    elif slot_type == 2:
        # First person: 1500; each extra person: 1200.
        amount = Decimal("1500") + (Decimal("1200") * (qty - 1))
    else:
        amount = Decimal("2500") * qty
        if qty >= 3:
            amount = amount * Decimal("0.90")

    if home:
        amount += Decimal("400")

    return amount.quantize(Decimal("0.01"))
