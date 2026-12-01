"""Sell ice to a penguin, in one line.

Writes a single sales line to /output/entry.txt (UTF-8, 1-199 chars).
Python standard library only. Deterministic: no reads, no network,
no randomness, no time dependence.
"""

import os

# --- Named parts of the line -------------------------------------------
# Setup: the penguin pebble economy -- rent is paid in pebbles.
SETUP = "Your landlord charges rent in pebbles; "
# Offer: one pebble buys the cube. Second beat: the cube is a chandelier.
OFFER = "I charge one pebble for a chandelier that drips, sparkles, "
# Close: concrete visual, and a reason to buy -- it refills itself.
CLOSE = "and refills itself every morning."

EXPECTED_LENGTH = 131


def build_line() -> str:
    """Assemble the sales line from its named parts, in order."""
    return SETUP + OFFER + CLOSE


LINE = build_line()


def validate_line(line: str) -> None:
    """Enforce the competition's output contract before writing."""
    assert 1 <= len(line) <= 199, "line must be 1-199 characters"
    assert len(line) == EXPECTED_LENGTH, "line length changed unexpectedly"
    assert line.strip() == line, "line must not be only whitespace"
    assert "\n" not in line, "line must be a single line"


def main() -> None:
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
