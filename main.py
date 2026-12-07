#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Prints the one-line portrait of Indonesia to stdout and saves it
to /output/entry.txt (the path the grader reads) and to ./entry.txt.
"""

import os

LINE = (
    "Indonesia: 17,000 islands stitched together by sea, spice, "
    "and smiles \u2014 one country, a hundred worlds."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
