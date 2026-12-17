#!/usr/bin/env python3
"""Customer Service for an Imaginary Customer — my job, explained to Grandma.

No app jargon: a motorbike, a phone that acts like the boss, and coming
home with earnings and a funny story.
"""

import os

TITLE = "Customer Service for an Imaginary Customer"

EXPLANATION = (
    "Nek, aku tukang antar orang dan makanan pakai motor; HP-ku yang jadi "
    "bosnya, bunyi tit-tit, aku jalan, yang penting pulang bawa rezeki dan cerita lucu."
)


def build_entry() -> str:
    words = EXPLANATION.split()
    assert len(words) == 25, f"explanation must stay 25 words, got {len(words)}"
    return EXPLANATION + "\n"


def output_dir() -> str:
    """$MAKEFUN_OUTPUT_DIR first, then /output, then a local output/."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main() -> None:
    entry = build_entry()
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry, end="")


if __name__ == "__main__":
    main()
