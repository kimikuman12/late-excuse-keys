#!/usr/bin/env python3
"""Write the one-line late excuse entry."""

import os
from pathlib import Path

LINE = (
    "My toddler froze my car keys in an ice-cube tray "
    "'to keep them fresh,' then held them hostage for my last popsicle."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
