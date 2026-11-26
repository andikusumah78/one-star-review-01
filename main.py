#!/usr/bin/env python3
"""One-Star Review of Something Essential - make.fun entry.

Writes one deadpan one-star review (at most 160 characters) of an
everyday essential to /output/entry.txt.

Pure standard library, deterministic: the same bytes on every run.
"""

import os

REVIEW_TEXT = "Mondays: one star. They arrive on time every week and have never once brought anything I asked for."
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_path():
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR if set.

    The grader may point the output elsewhere; anything else is the
    default /output/entry.txt. The directory is created if missing.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def validate_review(text):
    """The gate accepts UTF-8 text of 1 to 160 characters, one line."""
    assert 1 <= len(text) <= 160, "review must be 1-160 characters"
    assert text == text.strip(), "review must not have leading/trailing whitespace"
    assert "\n" not in text, "review must be a single line"
    return text


def main():
    path = resolve_output_path()
    text = validate_review(REVIEW_TEXT)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
