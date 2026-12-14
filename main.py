"""Alarm Clock Excuse entry.

Deterministic, standard library only. Writes one funny line
(at most 200 characters), in the alarm clock's own voice,
to /output/entry.txt.
"""

import os

# Revision: the clock rang, was snoozed, insulted and thrown;
# quitting is the punchline, so the excuse stays one tight line.
TEXT = (
    "I did ring at 7. You snoozed me nine times, called me toxic, "
    "then threw me at the wall—so I took the hint and let you "
    "ruin your own morning."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
