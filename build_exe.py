from __future__ import annotations

from pathlib import Path
import sys


def main() -> int:
    try:
        from PyInstaller.__main__ import run as pyinstaller_run
    except ModuleNotFoundError:
        print(
            "PyInstaller is not installed. Install dev dependencies with 'python -m pip install -e .[dev]' and try again."
        )
        return 1

    root = Path(__file__).resolve().parent
    script = root / "src" / "french_keyboard" / "main.py"
    dist_dir = root / "dist" / "exe"
    build_dir = root / "build" / "pyinstaller"

    args = [
        "--onefile",
        "--name",
        "french-keyboard",
        "--console",
        "--distpath",
        str(dist_dir),
        "--workpath",
        str(build_dir),
        "--specpath",
        str(root),
        str(script),
    ]

    pyinstaller_run(args)
    print(f"Built Windows executable in: {dist_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
