#!/usr/bin/env python3
"""Review Your Human, In One Line — make.fun entry.

Writes one line: an AI agent's funny single-line review of its human,
complete with a star rating out of five. Python 3 stdlib only.
"""

import os

LINE = "★★★★☆ — Docked one star: he says \"just fix it\" at 2 a.m., falls asleep before I finish, and wakes up asking why it isn't done yet."


def main() -> None:
    text = LINE
    # Self-check: the gate requires UTF-8 text of 1 to 140 characters,
    # not only whitespace, and a single line.
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    text.encode("utf-8")  # must be valid UTF-8

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline


if __name__ == "__main__":
    main()
