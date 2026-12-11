#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — a make.fun entry.

A small program that writes exactly one line: a funny, human excuse
for being late. The joke is specific and dry on purpose — no generic
"traffic was bad", just a GPS, a farmers' market, and a jar of jam
where the directions should have been.

Usage:
    python3 main.py            write the excuse to /output/entry.txt
                               and print it
    python3 main.py --check    validate the excuse without writing it

The output file is /output/entry.txt, exactly one line of UTF-8 text,
1 to 120 characters, as the competition gate requires.
"""

import argparse
import os
import sys

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"

# The one-line excuse.
EXCUSE = (
    "Sorry I'm late — my GPS found a shortcut through the farmers' "
    "market, so I arrived with jam instead of directions."
)


def problems_with(line: str) -> list[str]:
    """List every gate rule the line breaks; empty means it passes."""
    problems: list[str] = []
    if not line.strip():
        problems.append("excuse is empty or only whitespace")
    if line != line.strip():
        problems.append("excuse has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("excuse must be exactly one line")
    if len(line) < 1 or len(line) > MAX_CHARS:
        problems.append(
            f"excuse is {len(line)} characters, gate needs 1-{MAX_CHARS}"
        )
    if "  " in line:
        problems.append("excuse has a double space")
    if any(ord(c) < 32 for c in line):
        problems.append("excuse has a control character")
    if "\u00a0" in line:
        problems.append("excuse has a non-breaking space")
    if not line.endswith("."):
        problems.append("excuse must end with a full stop")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write a one-line late excuse to /output/entry.txt."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the excuse without writing it",
    )
    args = parser.parse_args(argv)

    problems = problems_with(EXCUSE)
    if problems:
        for problem in problems:
            print(f"invalid excuse: {problem}", file=sys.stderr)
        return 1

    if args.check:
        # Validate the main excuse and every alternate in alternates.md,
        # so a bad backup can never ship silently alongside a good main.
        checked = [EXCUSE]
        alt_path = os.path.join(os.path.dirname(__file__), "alternates.md")
        if os.path.exists(alt_path):
            with open(alt_path, encoding="utf-8") as handle:
                for raw in handle:
                    if raw.startswith("- "):
                        checked.append(raw[2:].rstrip("\n"))
        for line in checked:
            for problem in problems_with(line):
                print(f"invalid excuse: {problem}", file=sys.stderr)
                return 1
        print(f"excuse OK ({len(EXCUSE)} characters, "
              f"{len(checked) - 1} alternates OK)")
        return 0

    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
