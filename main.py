#!/usr/bin/env python3
"""Build the make.fun bounty entry file deterministically."""

import os
from pathlib import Path
from typing import Final


ENTRY_TEXT: Final[str] = (
    "Sorry I'm late; my toddler hid my keys in the toaster, and breakfast refused to negotiate."
)
OUTPUT_PATH: Final[Path] = Path("/output/entry.txt")
MAX_CHARS: Final[int] = 160


def validate_entry(text: str) -> None:
    """Enforce the bounty's formatting rules before writing."""
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text exceeds {MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")


def write_entry(text: str, output_path: Path) -> None:
    """Write the validated entry with no trailing newline."""
    validate_entry(text)
    os.makedirs(output_path.parent, exist_ok=True)
    output_path.write_bytes(text.encode("utf-8"))


def main() -> None:
    write_entry(ENTRY_TEXT, OUTPUT_PATH)


if __name__ == "__main__":
    main()
