import unittest
from claims import calculate_claim

class TestClaims(unittest.TestCase):

    def test_claim_amount(self):
        self.assertEqual(calculate_claim(50000, 5000), 45000)

    def test_zero_deductible(self):
        self.assertEqual(calculate_claim(50000, 0), 50000)


if __name__ == "__main__":
    unittest.main()
