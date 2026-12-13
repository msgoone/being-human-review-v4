"""One-line review of being human: preloaded brain, no storage left.

Writes the single-sentence review to /output/entry.txt.
"""

import os

REVIEW = (
    "Brain came preloaded: 47 passwords, 3 grudges, every 2007 lyric, "
    "no room for Mom's birthday ★★☆☆☆"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
