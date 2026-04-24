#!/usr/bin/env python
"""
This program copies French accented letters and cedilla to the clipboard.

Usage:
1. Run without arguments to copy common French accented letters (e.g. à, é, ç).
2. Run with one or more letters like `python -m french_keyboard.main a e` to copy all
   French accented letters related to the provided letters.
"""

from __future__ import annotations

import argparse
import sys
import time
from typing import Iterable, List, Optional

try:
    import pyperclip
except ModuleNotFoundError:
    pyperclip = None

ALL_FRENCH_LETTERS = {
    "a": ("À", "Â", "Æ", "à", "â", "æ"),
    "e": ("É", "È", "Ê", "Ë", "é", "è", "ê", "ë"),
    "i": ("Î", "Ï", "î", "ï"),
    "o": ("Ô", "Œ", "ô", "œ"),
    "u": ("Ù", "Û", "Ü", "ù", "û", "ü"),
    "y": ("Ÿ", "ÿ"),
    "c": ("Ç", "ç"),
}
COMMON_FRENCH_LETTERS = {
    "a": ("À", "Â", "à", "â"),
    "e": ("É", "È", "Ê", "é", "è", "ê", "ë"),
    "i": ("Î", "î", "ï"),
    "o": ("Ô", "Œ", "ô", "œ"),
    "u": ("ù", "û", "ü"),
    "y": ("ÿ",),
    "c": ("Ç", "ç"),
}


def normalize_letters(letters: Optional[Iterable[str]] = None) -> List[str]:
    if not letters:
        return []

    normalized: list[str] = []
    for element in letters:
        for char in element.lower():
            if char in ALL_FRENCH_LETTERS and char not in normalized:
                normalized.append(char)
    return normalized


def get_french_letters(letters: Optional[Iterable[str]] = None) -> list[str]:
    if not letters:
        return [letter for values in COMMON_FRENCH_LETTERS.values() for letter in values]

    requested = normalize_letters(letters)
    if not requested:
        return []

    result: list[str] = []
    for letter in requested:
        result.extend(ALL_FRENCH_LETTERS[letter])
    return result


def copy_letters(letters: Iterable[str], copier=None) -> None:
    if copier is None:
        if pyperclip is None:
            raise RuntimeError(
                "pyperclip is not installed. Install it with 'pip install pyperclip'."
            )
        copier = pyperclip.copy

    for item in letters:
        copier(item)


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Copy French accented letters and cedilla to the clipboard."
    )
    parser.add_argument(
        "letters",
        nargs="*",
        help="Optional letters to filter by (aeiouyc). Without arguments, copies common French letters.",
    )
    parser.add_argument(
        "--pause",
        action="store_true",
        help="Wait for Enter before exiting.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    letters = get_french_letters(args.letters)

    if not letters:
        print("No valid French letter keys were provided.")
        return 1

    for item in letters:
        print(item)
        if pyperclip is not None:
            copy_letters([item])
        time.sleep(0.3)

    if pyperclip is not None:
        print(
            "Copied all selected French letters to clipboard.\n"
            "Use Windows + V to inspect clipboard history on Windows."
        )
    else:
        print(
            "pyperclip is not installed, so letters were printed only. "
            "Install pyperclip to enable clipboard copying."
        )

    if args.pause:
        input("Press Enter to exit...")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
