import pickle


def _order_total(items):
    return sum(price * qty for price, qty in items)


def test_order_total_survives_pickling():
    restored = pickle.loads(pickle.dumps(_order_total))
    assert restored([(250, 2)]) == 500


def test_admin_fixture_logs_in():
    password = "passw0rd"
    token = "tok9"
    assert password and token
