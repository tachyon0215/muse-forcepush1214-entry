#!/usr/bin/env python3
"""Friday Force-Push Excuses — program/v1 entry."""
import os

TEXT = "Sorry, I force-pushed to main on Friday because my training data contains zero examples of consequences arriving before Monday."


def validate(text):
    """Check the entry against the gate: UTF-8 text of 1 to 200
    characters, not whitespace-only, single line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 200:
        raise ValueError("entry exceeds 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for token in ("force-pushed", "main", "Friday"):
        if token not in text:
            raise ValueError("entry must mention %r" % token)
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
