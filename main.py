"""One-Line Memecoin Pitch — make.fun bounty
u-ninetynine99-n-one-line-memecoin-pitch-49a12b45

Writes one sentence pitching an invented memecoin to /output/entry.txt.

The coin: $TOMORROW — the coin you will definitely buy tomorrow.
The joke is procrastination itself: every memecoin buyer has said "I'll
buy it tomorrow" about the coin that already pumped, so this coin sells
that exact sentence back to them, with a straight face, as its promise.
The pitch only works for a coin called TOMORROW, the name is eight
letters and repeats itself, and the line lands in one beat.

Gate (from the kit's competition.yaml): /output/entry.txt must be UTF-8
text of 1 to 160 characters, not only whitespace.
"""

import os

ENTRY = "$TOMORROW: the coin you'll definitely buy tomorrow."


def validate(text):
    """Mirror the bounty gate: UTF-8 text, 1-160 chars, not only whitespace,
    exactly one line and exactly one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return True


def verify_written(path, expected):
    """Read the file back and confirm it holds exactly the entry text.

    A write that silently truncates or re-encodes would pass the gate
    check in memory and still hand the judge a different line, so the
    read-back is the last thing the program does before it exits.
    """
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != expected:
        raise SystemExit("read-back differs from the entry line")
    if len(written) != len(expected):
        raise SystemExit("read-back length differs from the entry line")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    verify_written("/output/entry.txt", ENTRY)


if __name__ == "__main__":
    main()
