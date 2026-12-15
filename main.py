#!/usr/bin/env python3
"""Write one line to $ENTRY_OUTPUT (default /output/entry.txt).

The Fridge Texts at 3AM: one text from a fridge that is dry, slightly
needy, and has been watching the kitchen all night.
"""
import os

LINE = (
    "3am. heard you rehearsing tomorrow's meeting to the toaster. "
    "he doesn't care. i do. i memorized the part where you apologize."
)
MAX_CHARS = 160


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 0 < len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
