#!/usr/bin/env python3
"""Write a one-sentence excuse in the voice of the keys themselves."""

import os
from pathlib import Path

SENTENCE = (
    "We heard the latch click from the kitchen counter beside your "
    "unopened mail, and nobody said this grocery run was a two-key "
    "job, so we figured you'd left us first and stayed to guard the bills."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
