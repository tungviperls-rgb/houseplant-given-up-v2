#!/usr/bin/env python3
"""Write one line from a houseplant that has given up."""

import os
from pathlib import Path

LINE = "I faked one new leaf in April, Jess; you posted 'thriving!' and retired from watering me entirely."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
