from orders import Order

FREE_DELIVERY_CENTS = 5_000
DELIVERY_CENTS = 495


def net_cents(order: Order) -> int:
    return order.gross_cents - order.coupon_cents


def delivery_cents(order: Order) -> int:
    if order.pickup or order.gross_cents >= FREE_DELIVERY_CENTS:
        return 0
    return DELIVERY_CENTS


def credit_to_date_cents(order: Order, returned: int) -> int:
    if not 0 <= returned <= order.units:
        raise ValueError("invalid cumulative return")
    total = net_cents(order)
    if returned == order.units:
        return total
    unit_credit = total // order.units
    return unit_credit * returned
