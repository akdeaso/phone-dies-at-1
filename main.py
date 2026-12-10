"""One-line joke entry: Phone Dies at 1%.

Writes a single joke line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR when set, otherwise /output), per the kit rules:
UTF-8 text of 1 to 140 characters, one line only.
"""

import os
import sys

ENTRY = (
    "At 1%, my phone died holding my two-factor login code, so the "
    "only witness that I'm really me is now a black screen."
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(text):
    """Raise ValueError unless text is one clean line within the limits."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if text != text.strip():
        raise ValueError("entry text has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry text contains a control character")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry text length %d outside %d-%d characters"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
