#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

Writes one line, in the phone's own voice, to entry.txt inside the
output directory: $MAKEFUN_OUTPUT_DIR when set, /output otherwise.

The line is checked against the competition gate before it is written:
UTF-8 text, 1 to 200 characters, not only white space, a single line.
"""

import os

LINE = "I've been on 1% for forty minutes. I'm not dying \u2014 I'm just dramatic, like you."

MAX_CHARS = 200


def gate(line: str) -> None:
    """Refuse anything the scorer's gate would refuse."""
    assert isinstance(line, str)
    assert line == line.strip(), "entry must not start or end with white space"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1 to {MAX_CHARS} characters, got {len(line)}"
    )
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
