#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Prints the one-line portrait of Indonesia to stdout and saves it
to /output/entry.txt (the path the grader reads) and to ./entry.txt.
"""

LINE = (
    "Indonesia: 17,000 islands stitched together by sea, spice, "
    "and smiles \u2014 one country, a hundred worlds."
)


def main() -> None:
    print(LINE)
    for path in ("/output/entry.txt", "entry.txt"):
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
