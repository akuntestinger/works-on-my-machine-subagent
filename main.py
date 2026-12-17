#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes the one-line excuse to /output/entry.txt.
"""
import os

LINE = (
    "The README says 'works on my machine' because I spawned a subagent to test it, "
    "it reported 'all green,' and I believed it like a parent "
    "believes a kid brushed his teeth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
