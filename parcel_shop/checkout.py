from orders import Order
from pricing import delivery_cents, net_cents


def quote(order: Order) -> dict[str, int]:
    goods = net_cents(order)
    shipping = delivery_cents(order)
    return {"goods": goods, "shipping": shipping, "due": goods + shipping}


def invoice(order: Order) -> dict[str, int]:
    amounts = quote(order)
    return {"charge": amounts["due"], "max_credit": amounts["goods"]}
