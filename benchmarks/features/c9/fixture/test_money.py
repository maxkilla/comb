import unittest
from decimal import Decimal

from shop.money import parse_price


class TestMoney(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_price("$12.50"), Decimal("12.50"))


if __name__ == "__main__":
    unittest.main()
