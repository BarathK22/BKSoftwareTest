import unittest
from converter import int_to_roman

class TestIntToRoman(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(int_to_roman(1), 'I')
        self.assertEqual(int_to_roman(2), 'II')
        self.assertEqual(int_to_roman(3), 'III')
        self.assertEqual(int_to_roman(4), 'IV')
        self.assertEqual(int_to_roman(5), 'V')
        self.assertEqual(int_to_roman(9), 'IX')
        self.assertEqual(int_to_roman(10), 'X')

    def test_complex(self):
        self.assertEqual(int_to_roman(58), 'LVIII')      # 50 + 5 + 3
        self.assertEqual(int_to_roman(1994), 'MCMXCIV') # 1000 + 900 + 90 + 4

    def test_bounds_and_invalid(self):
        self.assertEqual(int_to_roman(3999), 'MMMCMXCIX')
        with self.assertRaises(ValueError):
            int_to_roman(0)
        with self.assertRaises(ValueError):
            int_to_roman(4000)
        with self.assertRaises(ValueError):
            int_to_roman(-1)
        with self.assertRaises(ValueError):
            int_to_roman(3.14)

if __name__ == '__main__':
    unittest.main()
