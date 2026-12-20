#!/usr/bin/env python3
"""Write one mom-text one-liner to the entry file, checking the gate first."""

import os
import sys

# Revised line: caps lock, a signed sign-off, and a private confession
# that lands in the family group chat — brother included.
LINE = (
    "HI SWEETIE, THIS IS MOM TEXTING. DON'T TELL YOUR BROTHER, "
    "BUT YOU'RE MY FAVORITE. WHY IS HE IN THIS CHAT?? -MOM"
)

GATE_MAX = 120


def check_gate(text: str) -> None:
    """Fail loudly if the line would not pass the sealed gate."""
    checks = (
        ("non-empty", bool(text.strip())),
        ("single line", "\n" not in text and "\r" not in text),
        ("within 120 chars", 1 <= len(text) <= GATE_MAX),
        ("utf-8 encodable", bool(text.encode("utf-8"))),
    )
    failed = [name for name, ok in checks if not ok]
    if failed:
        raise SystemExit(f"gate check failed: {', '.join(failed)}")


def main(argv: list[str]) -> int:
    check_gate(LINE)
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
