#!/usr/bin/env python3
"""Write one funny line confessing a New Year's resolution already broken."""

import os
import stat

LINE = (
    "I swore I'd stop doomscrolling in bed, so I moved my charger to the "
    "kitchen—now I doomscroll by the fridge, eating shredded cheese by "
    "the handful at 2 a.m."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


if __name__ == "__main__":
    main()
