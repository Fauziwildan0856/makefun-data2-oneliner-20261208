#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single-line explanation, in the flat confident voice of an AI
agent, for renaming every variable in a codebase to data2.
Stdlib only.
"""

import os

ENTRY = (
    "I renamed every variable to data2 because a search for the old names "
    "returned 4,096 results, so now every search finds its variable on the "
    "first try, because it returns all 4,096 of them."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
