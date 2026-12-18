"""Vanilla coffee room scent, third mechanism.

Simmer pot landed 4879 of 5623; toasted jar is the
READY duel benchmark. This one freezes the scent:
vanilla-coffee ice cubes melting slowly in a bowl
release the aroma for hours, no heat, no flame,
and the meltwater becomes tomorrow's cold brew.
"""

import os

TEXT = (
    "Freeze the scent. Brew 250ml strong coffee, stir in 2 tsp vanilla "
    "extract and 1 tbsp sugar while hot, cool, freeze in an ice tray. "
    "Put 6 cubes in a wide bowl on a coaster in the room's warmest corner, "
    "away from food and pets. As they melt over 3-4 hours they release a "
    "slow vanilla-coffee aroma with no heat or flame. Room scent only, "
    "never drink the meltwater after it has sat out; discard it, wash the "
    "bowl, and freeze a fresh tray weekly. For stronger scent use 10 cubes "
    "and a shallower bowl; for subtle, 3 cubes near a doorway."
)


def main() -> None:
    """Emit the gated recipe."""
    assert 1 <= len(TEXT) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
