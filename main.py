#!/usr/bin/env python3
"""One Star, Five Stars for the Food — make.fun bounty entry.

Writes one sentence to /output/entry.txt: an alien tourist's one-star
review of planet Earth that still slips in a real compliment about the
food. Standard library only, no network access, fully deterministic —
every run writes the same sentence.
"""

import os

ENTRY = (
    "One star: I crossed twelve galaxies to find a species that charges "
    "rent for gravity and argues about lines on maps \u2014 but the ramen "
    "broth alone almost justified the trip."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
