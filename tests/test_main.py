"""Tests for french_keyboard module."""

import unittest
from unittest.mock import MagicMock, call, patch

from src.french_keyboard.main import (
    COMMON_FRENCH_LETTERS,
    ALL_FRENCH_LETTERS,
    copy_letters,
    get_french_letters,
    normalize_letters,
    parse_args,
)


class TestFrenchKeyboard(unittest.TestCase):
    """Test cases for French keyboard functionality."""

    def test_get_french_letters_default(self):
        expected = [letter for values in COMMON_FRENCH_LETTERS.values() for letter in values]
        self.assertEqual(get_french_letters(), expected)

    def test_get_french_letters_single_letter(self):
        self.assertEqual(get_french_letters(["a"]), list(ALL_FRENCH_LETTERS["a"]))

    def test_get_french_letters_multiple_letters(self):
        expected = list(ALL_FRENCH_LETTERS["a"]) + list(ALL_FRENCH_LETTERS["e"])
        self.assertEqual(get_french_letters(["ae"]), expected)

    def test_normalize_letters_filters_invalid_values(self):
        self.assertEqual(normalize_letters(["Az", "q", "C"]), ["a", "c"])

    def test_copy_letters_uses_custom_copier(self):
        copier = MagicMock()
        copy_letters(["À", "é"], copier=copier)
        copier.assert_has_calls([call("À"), call("é")])

    def test_copy_letters_fails_when_pyperclip_missing(self):
        import src.french_keyboard.main as main_module

        original_pyperclip = main_module.pyperclip
        main_module.pyperclip = None
        try:
            with self.assertRaises(RuntimeError):
                copy_letters(["À"])
        finally:
            main_module.pyperclip = original_pyperclip

    def test_parse_args_default(self):
        args = parse_args([])
        self.assertEqual(args.letters, [])
        self.assertFalse(args.pause)

    def test_main_with_letters(self):
        import src.french_keyboard.main as main_module

        original_pyperclip = main_module.pyperclip
        main_module.pyperclip = object()
        try:
            with patch("src.french_keyboard.main.copy_letters") as copy_mock, patch(
                "src.french_keyboard.main.time.sleep",
                return_value=None,
            ):
                result = main_module.main(["a"])

            self.assertEqual(result, 0)
            self.assertTrue(copy_mock.called)
        finally:
            main_module.pyperclip = original_pyperclip


if __name__ == "__main__":
    unittest.main()
