import unittest

from shop.orders import calc


class Orders(unittest.TestCase):
    def test_total(self):
        self.assertEqual(calc([(2, 10)]), 24.0)
