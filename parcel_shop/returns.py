from orders import Order
from pricing import credit_to_date_cents


def issue_credit(order: Order, previous: int, quantity: int) -> dict[str, int]:
    if quantity <= 0:
        raise ValueError("return quantity must be positive")
    before = credit_to_date_cents(order, previous)
    after = credit_to_date_cents(order, previous + quantity)
    return {"refund": after - before, "credited": after}
