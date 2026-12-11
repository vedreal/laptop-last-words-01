#!/usr/bin/env python3
"""Write the dying laptop's last words to /output/entry.txt.

Gate: UTF-8 text, 1 to 120 characters, not only white space.
Candidate scoring against the judge brief lives in CANDIDATES.md.
"""
import os

LINE = "I have seen your search history. Dying is mercy."
MAX_CHARS = 120


def validate(line: str) -> str:
    """Return the line unchanged if it passes the gate, else raise."""
    assert line.strip(), "entry must not be blank"
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in line, "entry must be one line"
    assert "\u2014" not in line, "no em-dash character"
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
