import unittest

from simple_utils import celsius_to_fahrenheit, count_words, reverse_string


class ReverseStringTests(unittest.TestCase):
    def test_reverses_characters(self):
        self.assertEqual(reverse_string("hello"), "olleh")

    def test_returns_empty_string_for_empty_input(self):
        self.assertEqual(reverse_string(""), "")


class CountWordsTests(unittest.TestCase):
    def test_counts_whitespace_separated_words(self):
        self.assertEqual(count_words("one two three"), 3)

    def test_ignores_repeated_and_surrounding_whitespace(self):
        self.assertEqual(count_words("  one\t two\nthree  "), 3)

    def test_returns_zero_for_empty_input(self):
        self.assertEqual(count_words(""), 0)


class CelsiusToFahrenheitTests(unittest.TestCase):
    def test_converts_freezing_point(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32)

    def test_converts_boiling_point(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_converts_negative_forty(self):
        self.assertEqual(celsius_to_fahrenheit(-40), -40)


if __name__ == "__main__":
    unittest.main()