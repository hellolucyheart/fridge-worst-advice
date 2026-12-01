#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun bounty entry.

Writes one line of terrible advice from a smart fridge to /output/entry.txt.

The fridge, trying its honest best to help, reassures its owner that the
mouldy cheese in the back of the shelf is not spoiled at all: it is simply
going through its glow-up phase.

Standard library only. No network, no randomness, no input files.
Deterministic: every run writes the exact same bytes.
"""

import os

ENTRY = (
    "My fridge says the mouldy cheese isn't spoiled, "
    "it's just going through its glow-up phase."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 280 characters, a single line.
    # Fail loudly here rather than shipping an entry the gate would refuse.
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate allows 1-280")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
