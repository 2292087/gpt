import unittest
from policy import calculate_policy_premium

class TestPolicy(unittest.TestCase):

    def test_calculate_premium(self):
        self.assertEqual(calculate_policy_premium(2000, 200), 2200)

    def test_zero_tax(self):
        self.assertEqual(calculate_policy_premium(2000, 0), 2000)

if __name__ == "__main__":
    unittest.main()
