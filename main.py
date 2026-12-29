#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich.

The whole entry is one sentence: Pullman bread, a weighed fontina and
sharp-cheddar blend, mayonnaise on the outside, low covered heat, and
the trick of standing the sandwich on each edge at the end so the
melted cheese seals itself in instead of leaking onto the plate.

Running this writes that sentence to /output/entry.txt, after checking
it against the contest gate: one line, 1-200 characters, UTF-8, and
concrete about bread, cheese, fat, heat, and timing.
"""

import os
import sys

LINE = (
    "Mayo two 2cm Pullman slices outside, fill edge to edge with 45g "
    "grated fontina and 30g sharp cheddar, cook covered on low 3 min, "
    "flip uncovered 2 min, then stand on each edge 15s to seal the melt in."
)

REQUIRED = ("Pullman", "fontina", "cheddar", "Mayo", "low", "3 min", "2 min")


def check(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, gate allows 1-200")
    if not line.strip():
        raise ValueError("entry is only white space")
    if not line.endswith("."):
        raise ValueError("entry should be one complete sentence")
    missing = [word for word in REQUIRED if word not in line]
    if missing:
        raise ValueError(f"entry is missing concrete detail: {missing}")


def main() -> int:
    check(LINE)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
