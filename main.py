#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. Standard library only.

The line, after judge-testing 12 candidates against the brief (laptop's
own voice first, a real comic turn, one breath, a fresh angle):
the laptop was never helpless — it spent the whole day at one percent
running a little experiment on its owner, and the owner failed it.
"""

import os


LINE = (
    "I've been at one percent since 9 a.m. just to see if you'd notice "
    "the charger two feet away. You didn't. Goodbye."
)

# The gate allows 1 to 200 characters of UTF-8 text; keep the entry
# inside it by construction, and fail loudly instead of shipping a
# line the scorer would refuse.
MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
