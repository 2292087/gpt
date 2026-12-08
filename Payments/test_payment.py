import unittest
from payment import calculate_payment

class TestPayment(unittest.TestCase):

    def test_calculate_payment(self):
        self.assertEqual(calculate_payment(1000, 100), 1100)

    def test_zero_tax(self):
        self.assertEqual(calculate_payment(1000, 0), 1000)
