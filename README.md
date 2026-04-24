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

- Python 3.12+
- `pyperclip` for clipboard copy support

If `pyperclip` is not installed, the program will still print French letters to the console.

## Usage

Run without arguments to print and copy common French letters:

```bash
python -m french_keyboard.main
```

Run with one or more letters to copy all accented letters associated with them:

```bash
python -m french_keyboard.main a e c
```

Available letters are: `a`, `e`, `i`, `o`, `u`, `y`, `c`.

### Optional flag

```bash
python -m french_keyboard.main --pause
```

Waits for Enter before exiting.

## Notes

- On Windows, use `Win + V` to inspect clipboard history.
- The command copies each accented character sequentially so clipboard history can capture multiple values.

## Tests

Run the test suite with:

```bash
python -m pytest
```
