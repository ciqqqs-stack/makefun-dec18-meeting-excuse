#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

Writes one English sentence of at most 20 words (and at most 150
characters) to entry.txt in $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""
import os
from pathlib import Path

LINE = (
    "Sorry — my calendar reminded me, I dismissed it confidently, and "
    "apparently that counted as the only meeting I attended."
)
MAX_CHARS = 150
MAX_WORDS = 20


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max is {MAX_CHARS}")
    words = [w for w in line.replace("—", " ").split() if w.strip(".,!?")]
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, max is {MAX_WORDS}")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
