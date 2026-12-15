from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    units: int
    unit_cents: int
    coupon_cents: int = 0
    pickup: bool = False

    def __post_init__(self):
        if self.units < 1 or self.unit_cents < 0:
            raise ValueError("invalid order")
        if not 0 <= self.coupon_cents <= self.gross_cents:
            raise ValueError("invalid coupon")

    @property
    def gross_cents(self) -> int:
        return self.units * self.unit_cents
