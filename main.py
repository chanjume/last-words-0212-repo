#!/usr/bin/env python3
"""Last Words at One Percent — one dying line from a phone battery at 1%.

Writes the entry to /output/entry.txt (gate: UTF-8, 1-200 chars, one line).
"""
import os

ENTRY = "Dave, it's 03:12 and I'm at 1% — your 47 unread messages can wait, but I just sent your 2 a.m. draft to your boss, and now I'm gone."
# Dave named, 03:12 + 1% + 47 counted; second beat escalates irreversibly:
# the unsent 2 a.m. draft is already with the boss, and the screen is going black.

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    main()
