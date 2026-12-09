"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line -- the review a cat would write about its human's
life choices -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, standard library only, no randomness, no clock, no network.
"""

import os

LINE = (
    "Two stars. Great lap, terrible life choices: he works nights, "
    "eats standing up, and chases a red dot he'll never catch."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate: the entry must be 1-199 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert LINE.strip(), "line must not be only whitespace"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
