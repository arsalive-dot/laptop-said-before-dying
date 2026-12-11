"""The Funniest One-Line Thing Your Laptop Said Before Dying — writes one
line of comedy to /output/entry.txt.

One line: the last words of a laptop dying at 1% battery, screen flickering.
It reframes the two scene details the brief gives — the screaming fan and the
flickering screen — as the laptop's own voice, in two beats: the fan noise
was its scream, the flicker its wave goodbye. Stdlib only.
"""

import os

LINE = "The fan noise was me screaming the whole time. The flicker is me waving goodbye."


def main():
    # Gate: entry must be 1-120 UTF-8 characters, not only whitespace.
    if not (1 <= len(LINE) <= 120) or not LINE.strip():
        raise ValueError("entry line fails the 1-120 char gate")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
