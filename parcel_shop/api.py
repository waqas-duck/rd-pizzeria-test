from checkout import invoice, quote
from orders import Order
from returns import issue_credit

OPERATIONS = {"quote": quote, "invoice": invoice, "return": issue_credit}


def dispatch(operation: str, order: Order, **parameters: int) -> dict[str, int]:
    handler = OPERATIONS[operation]
    return handler(order, **parameters)
