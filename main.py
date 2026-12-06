#!/usr/bin/env python3
"""One Line, One Excuse — writes a single excuse sentence to entry.txt.

The program writes exactly one line of text (no trailing newline) to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt), where the
sealed gate scorer reads it. The line itself is the entry.
"""

import os

LINE = "We are delaying our biggest game because the rain we programmed for one level has now fallen for 214 straight in-game days, and the NPCs have started building an ark."


def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry is {len(LINE)} characters, gate needs 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
