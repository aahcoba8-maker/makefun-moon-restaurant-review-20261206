"""One-sentence Moon restaurant review entrypoint.

Writes a single review sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), exactly as the gate requires:
one line, 1-240 characters, UTF-8.
"""

import os

REVIEW = "2/5: the roast was superb, but one lunar day lasts a month, so our booking stretched into a fortnight, the bread went stale on day nine, and the bill still came before sunset; book only if your diary runs on moon time."


def validate(text):
    """Refuse to write anything that would fail the contest gate."""
    if not text or text != text.strip():
        raise ValueError("review must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError("review must be 1-240 characters, got %d" % len(text))


def main():
    validate(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    return path


if __name__ == "__main__":
    main()
