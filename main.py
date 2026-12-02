#!/usr/bin/env python3
"""Late Again entry 1: write the one-line excuse to /output/entry.txt."""

import os

LINE = "My lift broke down with me in it, and the rescue team stopped for coffee on the way."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back check against the bounty gate: 1-159 chars, one line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 159, f"entry length {len(text)} outside gate"
    assert "\n" not in text, "entry must be a single line"
    assert text == LINE, "entry.txt differs from the intended line"
    print(f"wrote /output/entry.txt: {len(text)} chars, 1 line")

if __name__ == "__main__":
    main()
