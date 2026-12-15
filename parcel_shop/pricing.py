from orders import Order

FREE_DELIVERY_CENTS = 5000
DELIVERY_CENTS = 495


def net_cents(order: Order) -> int:
    return order.gross_cents - order.coupon_cents


def delivery_cents(order: Order) -> int:
    if order.pickup:
        return 0
    if net_cents(order) >= FREE_DELIVERY_CENTS:
        return 0
    return DELIVERY_CENTS


def credit_to_date_cents(order: Order, returned: int) -> int:
    if not 0 <= returned <= order.units:
        raise ValueError("invalid cumulative return")
    return net_cents(order) * returned // order.units
