import unittest

from api import dispatch
from orders import Order


class OrderTests(unittest.TestCase):
    def test_standard_delivery(self):
        result = dispatch("quote", Order(2, 1250, 100))
        self.assertEqual(result, {"goods": 2400, "shipping": 495, "due": 2895})

    def test_free_delivery_at_threshold(self):
        self.assertEqual(dispatch("invoice", Order(2, 2500))["charge"], 5000)

    def test_pickup(self):
        self.assertEqual(dispatch("quote", Order(1, 400, pickup=True))["due"], 400)

    def test_complete_return(self):
        result = dispatch("return", Order(3, 1000, 1), previous=0, quantity=3)
        self.assertEqual(result, {"refund": 2999, "credited": 2999})

    def test_second_return(self):
        result = dispatch("return", Order(4, 1000, 200), previous=1, quantity=2)
        self.assertEqual(result, {"refund": 1900, "credited": 2850})

    def test_over_return(self):
        with self.assertRaises(ValueError):
            dispatch("return", Order(2, 1000), previous=1, quantity=2)
