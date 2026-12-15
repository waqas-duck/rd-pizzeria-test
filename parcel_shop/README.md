# Parcel Shop

A small, dependency-free service for single-SKU orders. Run the suite with
`python -m unittest -v` from this directory using Python 3.10 or newer.

Each order has identical units and one fixed coupon for the whole order.
All amounts use integer cents. Delivery costs 495 cents unless the order
is picked up or the merchandise total **after the coupon** is at least
5,000 cents. Delivery is never refundable.

For k of n units returned, the cumulative credit is the merchandise total
after the coupon times k divided by n, rounded down once to whole cents.
Each return pays the difference between the new and previous cumulative
credits. A full return therefore refunds exactly the discounted goods.

Call `api.dispatch(operation, order, **parameters)` with an `orders.Order`.
Supported operations are `quote`, `invoice` and `return`. Only the last
one takes additional parameters, `previous` and `quantity`.
