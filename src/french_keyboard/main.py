#!/usr/bin/env python
"""
This program copies French accented letters and cedilla to the clipboard.

Usage:
1. Run without arguments to copy common French accented letters (e.g. à, é, ç).
2. Run with one or more letters like `python -m french_keyboard.main a e` to copy all
   French accented letters related to the provided letters.
3. Run with --gui to launch the interactive GUI for selecting letters.
"""

from __future__ import annotations

import argparse
import sys
import time
import tkinter as tk
from tkinter import messagebox, scrolledtext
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
    parser.add_argument(
        "--gui",
        action="store_true",
        help="Launch the interactive GUI for selecting French letters.",
    )
    return parser.parse_args(argv)


class FrenchLetterGUI:
    """GUI for selecting and copying French accented letters."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("French Keyboard - Letter Selector")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        self.selected_letters: set[str] = set()

        # Title
        title_label = tk.Label(
            root,
            text="Select French Letters to Copy",
            font=("Arial", 14, "bold"),
        )
        title_label.pack(pady=10)

        # Letter selection buttons
        buttons_frame = tk.Frame(root)
        buttons_frame.pack(pady=10)

        self.letter_buttons: dict[str, tk.Button] = {}
        for letter in "aeiouyc":
            btn = tk.Button(
                buttons_frame,
                text=letter.upper(),
                font=("Arial", 12),
                width=4,
                command=lambda l=letter: self.toggle_letter(l),
            )
            btn.pack(side=tk.LEFT, padx=5)
            self.letter_buttons[letter] = btn

        # Preview area
        preview_label = tk.Label(root, text="Selected Letters:", font=("Arial", 10, "bold"))
        preview_label.pack(pady=(10, 0))

        self.preview = scrolledtext.ScrolledText(
            root,
            height=8,
            width=60,
            font=("Arial", 10),
            state=tk.DISABLED,
        )
        self.preview.pack(pady=5, padx=10)

        # Button frame for actions
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        copy_btn = tk.Button(
            button_frame,
            text="Copy Selected",
            command=self.copy_selected,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10),
            width=15,
        )
        copy_btn.pack(side=tk.LEFT, padx=5)

        clear_btn = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_selection,
            bg="#f44336",
            fg="white",
            font=("Arial", 10),
            width=15,
        )
        clear_btn.pack(side=tk.LEFT, padx=5)

        self.update_preview()

    def toggle_letter(self, letter: str) -> None:
        """Toggle selection of a letter."""
        if letter in self.selected_letters:
            self.selected_letters.remove(letter)
            self.letter_buttons[letter].config(relief=tk.RAISED, bg="SystemButtonFace")
        else:
            self.selected_letters.add(letter)
            self.letter_buttons[letter].config(relief=tk.SUNKEN, bg="#e0e0e0")

        self.update_preview()

    def clear_selection(self) -> None:
        """Clear all selections."""
        self.selected_letters.clear()
        for btn in self.letter_buttons.values():
            btn.config(relief=tk.RAISED, bg="SystemButtonFace")
        self.update_preview()

    def update_preview(self) -> None:
        """Update the preview of selected letters."""
        self.preview.config(state=tk.NORMAL)
        self.preview.delete(1.0, tk.END)

        if not self.selected_letters:
            self.preview.insert(tk.END, "(No letters selected)")
        else:
            letters = get_french_letters(list(self.selected_letters))
            self.preview.insert(tk.END, " ".join(letters))

        self.preview.config(state=tk.DISABLED)

    def copy_selected(self) -> None:
        """Copy selected letters to clipboard."""
        if not self.selected_letters:
            messagebox.showwarning("No Selection", "Please select at least one letter.")
            return

        letters = get_french_letters(list(self.selected_letters))

        if pyperclip is None:
            messagebox.showerror(
                "Error",
                "pyperclip is not installed. Install it with 'pip install pyperclip'.",
            )
            return

        try:
            for letter in letters:
                pyperclip.copy(letter)
                time.sleep(0.3)

            messagebox.showinfo(
                "Success",
                f"Copied {len(letters)} French letters to clipboard.\n"
                "Use Windows + V to inspect clipboard history.",
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy: {str(e)}")


def main(argv: Optional[list[str]] = None) -> int:
    args = parse_args(argv or sys.argv[1:])

    if args.gui:
        root = tk.Tk()
        app = FrenchLetterGUI(root)
        root.mainloop()
        return 0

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
