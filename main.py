#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note — a make.fun entry.

The clock tells it straight: it rang on time, got called a liar,
and watched its owner shop for a second opinion from his phone.
The joke is the appeal process — he sleeps through the verdict.
"""

import os

ENTRY = (
    "Please excuse him: I rang at 6, he called me a liar, asked "
    "his phone for a second opinion, and by the time it sided "
    "with me he'd fallen back asleep to appeal."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the excuse note, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the line would break the gate or the brief.

    Gate: UTF-8 text of 1 to 200 characters, not only white space.
    Brief: one funny line in the clock's own voice — so the line
    must stay a single line, speak as "I", and keep its beats:
    the ring, the accusation, the second opinion, the appeal.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, with no line breaks")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    required = {
        "clock's voice": "I rang at 6",
        "the accusation": "called me a liar",
        "second opinion": "second opinion",
        "the payoff": "asleep to appeal",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single line.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated line")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
