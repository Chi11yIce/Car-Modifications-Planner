import unittest
from unittest.mock import patch

from src.user_input import choose_from_menu, parse_budget, parse_menu_choice, prompt_for_budget


class ParseBudgetTests(unittest.TestCase):
    def test_accepts_dollar_signs_and_commas(self):
        self.assertEqual(parse_budget(" $2,500.50 "), 2500.50)

    def test_rejects_invalid_budgets(self):
        for text in ("", "   ", "cheap", "0", "-100", "nan", "inf", "0.004", "1000001"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_budget(text)


class ParseMenuChoiceTests(unittest.TestCase):
    def test_converts_to_zero_based_index(self):
        self.assertEqual(parse_menu_choice("1", 4), 0)
        self.assertEqual(parse_menu_choice(" 4 ", 4), 3)

    def test_rejects_invalid_choices(self):
        for text in ("", "0", "5", "-1", "1.5", "two"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_menu_choice(text, 4)


@patch("builtins.print")
class PromptTests(unittest.TestCase):
    def test_menu_asks_again_after_an_invalid_choice(self, _print):
        with patch("builtins.input", side_effect=["", "9", "2"]):
            self.assertEqual(choose_from_menu("Pick:", ["a", "b"]), 1)

    def test_budget_asks_again_after_an_invalid_amount(self, _print):
        with patch("builtins.input", side_effect=["lots", "1500"]):
            self.assertEqual(prompt_for_budget(), 1500)


if __name__ == "__main__":
    unittest.main()
