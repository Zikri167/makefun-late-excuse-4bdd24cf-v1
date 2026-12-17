#!/usr/bin/env python3
"""Print a one-line excuse for being late to work."""

import os

EXCUSE = (
    "Sorry I'm late — my toddler hid my keys in her toy oven "
    "and proudly served them right after I called a locksmith."
)


def main() -> None:
    text = EXCUSE.strip()
    if not text:
        raise ValueError("excuse must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("excuse must be between 1 and 140 characters")

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    except OSError:
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")

    print(f"Wrote {len(text)}-character excuse to {output_path}:")
    print(text)


if __name__ == "__main__":
    main()
