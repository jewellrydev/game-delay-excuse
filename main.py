#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single-sentence excuse for a game studio delaying its biggest
game yet again to the hardcoded artifact path /output/entry.txt.
"""

import os

ENTRY = (
    "Our lead dev pushed build 7.3 live with the final boss playable, so "
    "40,000 players have already beaten the game we're now delaying — "
    "refunds open Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
