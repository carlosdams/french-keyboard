# French Keyboard Documentation

## Overview

This is a utility for copying French accented letters and cedilla to the clipboard.

## Installation

```bash
pip install -e .
```

## Usage

### Run with default common letters
```bash
python -m french_keyboard.main
```

### Run with specific letters
```bash
python -m french_keyboard.main aeiouyc
```

## Features

- Copy all common French accented letters to clipboard
- Copy specific French letters by letter type
- Windows clipboard history integration

## Requirements

- Python 3.12, 3.13, and 3.14
- pyperclip module
- Windows clipboard history enabled
