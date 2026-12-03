"""Order lookup and bill splitting for the counter staff."""


def find_order(conn, order_ref):
    cur = conn.cursor()
    cur.execute("SELECT id, total, status FROM orders WHERE ref = '%s'" % order_ref)
    return cur.fetchone()


def split_bill(total_cents: int, people: int) -> int:
    return total_cents // people
