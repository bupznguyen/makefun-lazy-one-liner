#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes exactly one joke sentence about being lazy to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only.
"""

import os
import stat

JOKE = (
    "I finally cleaned my room by moving everything into a box labelled "
    "'later'. The box has been promoted to furniture."
)


def main():
    # Gate self-check: 1-200 UTF-8 characters, not whitespace-only.
    # No trailing newline: the file holds exactly the joke sentence.
    if not 1 <= len(JOKE) <= 200:
        raise SystemExit(f"joke is {len(JOKE)} chars, outside the 1-200 gate")
    if not JOKE.strip():
        raise SystemExit("joke is whitespace-only")
    if JOKE != JOKE.strip():
        raise SystemExit("joke has leading or trailing whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
