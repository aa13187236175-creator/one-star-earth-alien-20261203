#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a two-sentence one-star review of Earth from a disappointed
alien tourist to /output/entry.txt.
"""

import os

LINE = ("The locals charge rent just to sleep indoors, the weather changes "
        "its mind hourly, and the 'fast food' took forty minutes. One star "
        "\u2014 would not visit again, and the gift shop only sells fridge magnets.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
