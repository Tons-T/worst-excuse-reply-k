#!/usr/bin/env python3
"""Write the competition entry line to /output/entry.txt."""

import os

ENTRY = "I read all three paragraphs twice and drafted a thoughtful reply, then my thumb slipped and sent 'k' - which, honestly, is still the most accurate summary of my feelings."

# The entry must be written verbatim: exactly 170 characters, no trailing
# newline, so the file content is the line itself and nothing else.
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
