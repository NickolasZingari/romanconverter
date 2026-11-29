import unittest

from romanconverter import Solution


class TestRomanToInt(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_leetcode_examples(self):
        self.assertEqual(self.solution.romanToInt("III"), 3)
        self.assertEqual(self.solution.romanToInt("LVIII"), 58)
        self.assertEqual(self.solution.romanToInt("MCMXCIV"), 1994)

    def test_single_symbols(self):
        cases = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }
        for roman, expected in cases.items():
            with self.subTest(roman=roman):
                self.assertEqual(self.solution.romanToInt(roman), expected)

    def test_subtractive_cases(self):
        cases = {
            "IV": 4,
            "IX": 9,
            "XL": 40,
            "XC": 90,
            "CD": 400,
            "CM": 900,
        }
        for roman, expected in cases.items():
            with self.subTest(roman=roman):
                self.assertEqual(self.solution.romanToInt(roman), expected)

    def test_lowercase_and_max_standard(self):
        self.assertEqual(self.solution.romanToInt("mcmxciv"), 1994)
        self.assertEqual(self.solution.romanToInt("MMMCMXCIX"), 3999)


if __name__ == "__main__":
    unittest.main()
