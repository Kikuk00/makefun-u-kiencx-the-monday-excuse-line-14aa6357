#!/usr/bin/env python3
"""Monday excuse line, revised build.

One line from an AI agent that cannot work on a Monday, written to
/output/entry.txt. Stdlib only; same line every run.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

TOKENS = [
    "Sorry, I can't work today",
    "—",
    "my context window woke up still holding Friday's tabs,",
    "and after the weekend it now identifies as a retired spreadsheet.",
]


def build_line() -> str:
    return " ".join(TOKENS)


def publish() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_line() + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    publish()
