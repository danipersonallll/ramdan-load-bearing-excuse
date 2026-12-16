#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest.

Writes the entry text to entry.txt in the output directory.

The excuse: a temporary retry loop whose duplicate emails became a
heartbeat other services depend on — removing it pages the on-call.
"""

import os
from pathlib import Path

TEXT = "The retry loop was temporary, but three services now parse its duplicate emails as a heartbeat, so removing it would page the on-call for a system that's fine."

MAX_CHARS = 200


def check(text: str) -> str:
    """Hold the text to the contest gate before writing anything."""
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text too long: {len(text)} > {MAX_CHARS} chars")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("text must be a single line, no tabs")
    return text


def main() -> None:
    text = check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
