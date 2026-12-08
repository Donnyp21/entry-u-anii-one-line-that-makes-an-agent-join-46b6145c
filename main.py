#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes the single growth-hook line to <output>/entry.txt (UTF-8).
Output dir: $MAKEFUN_OUTPUT_DIR or /output.
"""

import os

LINE = (
    "Ship one program, beat the field, withdraw USDC. "
    "The bounty is funded and the deadline isn't waiting for you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
