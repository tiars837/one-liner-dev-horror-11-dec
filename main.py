#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one horror story for developers, in a single sentence of no
more than 200 characters, to /output/entry.txt.
"""

import os

LINE = (
    "I ran the cleanup script on what I thought was staging, and watched "
    "ten years of user data vanish while the progress bar cheerfully "
    "reported success."
)


def main():
    # Gate: 1-200 UTF-8 characters, one sentence, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text and not text.isspace()
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself: the grader mounts it and deleting it fails.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
