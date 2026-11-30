#!/usr/bin/env python3
"""Write one funny Monday morning commit message to /output/entry.txt.

Deterministic: the same LINE is written on every run.
"""

import os

LINE = "fix: You're absolutely right, I shouldn't have deployed at 9:03 on Monday. I've now deployed that build to staging and QA, so all three environments are broken consistently."


def write_and_verify(path: str, line: str) -> None:
    """Write ``line`` to ``path`` (no trailing newline) and verify the bytes."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))

    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError("written bytes do not match LINE")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("LINE must be 1-200 characters long")
    if not LINE.strip():
        raise ValueError("LINE must not be blank")

    write_and_verify("/output/entry.txt", LINE)


if __name__ == "__main__":
    main()
