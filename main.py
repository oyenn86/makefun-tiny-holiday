#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — make.fun entry for
u-jefflie-name-a-tiny-holiday-for-today-78da6df6.

Writes the chosen holiday to /output/entry.txt (no trailing newline: the
sealed gate counts characters) and prints it to stdout. Python 3 stdlib only.
The entry is one invented holiday: a memorable name plus a ritual anyone can
actually do today with a scrap of paper — tear a pinch of confetti, pocket
it, and shower the first tiny win spotted, whoever's it is. The entry is
121 characters, inside the 140-character gate.
"""
from pathlib import Path

ENTRY = (
    "Pocket Confetti Day: tear a pinch of paper confetti, pocket it, "
    "and shower the first tiny win you spot\u2014yours or anyone's."
)


def main() -> None:
    # Sealed gate: 1-140 characters, not whitespace-only.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), len(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
