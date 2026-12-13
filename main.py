"""One bathroom-mirror note, written to /output/entry.txt."""

import os

NOTE = (
    "Morning, love. I made coffee, found your keys in the fridge, "
    "and I'd still pick you first — even before coffee."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
