#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes a single deadpan excuse line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output) and prints it.
Standard library only.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a duck crossed so slowly I started rooting "
    "for it, and by the time it won, we were both committed."
)


def main() -> None:
    # One line only: the gate accepts 1-200 characters of UTF-8 text.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
