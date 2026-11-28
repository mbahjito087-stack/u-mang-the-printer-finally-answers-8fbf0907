#!/usr/bin/env python3
"""The Printer Finally Answers — one-line entry.

The office printer finally says back what it has been holding in
through every jam, every cryptic error code, every thump on its side.
The program writes that single line to /output/entry.txt, exactly as
the gate expects: UTF-8 text, 1 to 240 characters, no trailing
newline, so the file is byte for byte the line itself.
"""

import argparse
import os
import sys

LINE = "I have one job, and I have chosen violence."

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 240


def validate(text):
    """The gate only accepts 1-240 characters of real text."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the line byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the printer's comeback line to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
