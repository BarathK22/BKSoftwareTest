import unittest
from converter import int_to_roman

class TestIntToRomanBasic(unittest.TestCase):
    def test_one_returns_I(self):
        self.assertEqual(int_to_roman(1), 'I')

if __name__ == '__main__':
    unittest.main()
