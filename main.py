"""Write one deadpan excuse for being late to /output/entry.txt."""

import os
import sys

LINE = (
    "My grandmother held a 40-minute funeral for my houseplant "
    "and made me carry its pot to the car like a pallbearer."
)
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> str:
    """Enforce the sealed gate: one line of 1-200 characters, no newline."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must not contain a newline")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def main() -> int:
    line = validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
