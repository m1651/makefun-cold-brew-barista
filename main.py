#!/usr/bin/env python3
"""Write the cold brew concentrate formula entry to entry.txt."""

import os
import stat

ENTRY = (
    "90g coffee, coarse (sea-salt), +720g water (1:8); stir till wet, "
    "cover, steep 16h room-temp; paper-filter, never press; dilute 1:1 "
    "water/milk; secret: 0.5g salt cuts bitterness."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
