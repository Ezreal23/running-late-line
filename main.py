#!/usr/bin/env python3
"""Write a one-line excuse for running late."""

import os
from pathlib import Path

LINE = "My cat took my left shoe hostage and demanded treats; negotiations ran long."


def main() -> None:
    assert LINE.strip(), "entry must not be empty or only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
