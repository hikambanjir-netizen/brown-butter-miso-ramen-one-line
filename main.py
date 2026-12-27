#!/usr/bin/env python3
"""One-line recipe for the perfect bowl of ramen.

Writes a single sentence (200 characters or fewer) to /output/entry.txt,
or to the path in the ENTRY_OUTPUT environment variable when set.
"""

import os
from pathlib import Path

# Final judged sentence: broth build, browned-miso tare (the trick),
# fresh noodles with a precise time, and four toppings, in 196 characters.
ENTRY = (
    "Simmer 450ml chicken stock, ginger 10 min; brown 2tbsp white miso "
    "in 1tbsp butter to dark+nutty, whisk in 1tsp soy+sesame oil; add "
    "fresh ramen boiled 2 min; top: 6½-min egg, corn, scallions, nori."
)

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert ENTRY.count(".") == 1 and "\n" not in ENTRY


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
