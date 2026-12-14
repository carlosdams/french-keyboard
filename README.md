# french-keyboard

Python utility for French accented letters and cedilla.

## Installation

Install from source:

```bash
python -m pip install .
```

For editable installs during development:

```bash
python -m pip install -e .
```

## Requirements

- Python 3.12, 3.13, and 3.14
- `pyperclip` for clipboard copy support (optional)
- `build` to create source and wheel distributions (optional for packaging)

If `pyperclip` is not installed, the program will still print French letters to the console, but the clipboard functionality will be disabled.

## Usage

### GUI Mode (Recommended)

Launch the interactive GUI for selecting French letters:

```bash
python -m french_keyboard.main --gui
```

The GUI allows you to:
- Click letter buttons to select/deselect letters
- Preview all accented letters in real-time
- Copy all selected letters to the clipboard with one click

### Command Line

Run without arguments to print and copy common French letters:

```bash
python -m french_keyboard.main
```

Run with one or more letters to copy all accented letters associated with them:

```bash
python -m french_keyboard.main a e c
```

Available letters are: `a`, `e`, `i`, `o`, `u`, `y`, `c`.

### Optional Flags

```bash
python -m french_keyboard.main --pause
```

Waits for Enter before exiting (useful for command line testing).

## Notes

- On Windows, use `Win + V` to inspect clipboard history.
- The command copies each accented character sequentially so clipboard history can capture multiple values.
- The GUI requires tkinter, which is included with most Python installations.

## Build a Windows executable

Install the development dependencies first:

```bash
python -m pip install -e .[dev]
```

Then build the executable:

```bash
python build_exe.py
```

The generated Windows executable will be placed in `dist/exe/french-keyboard.exe`.

## Tests

Run the test suite with:

```bash
python -m pytest
```

