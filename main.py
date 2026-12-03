"""The Alarm Clock's Funniest Excuse.

Prints the alarm clock's one-line excuse for failing to wake its owner.
The excuse lives in one-liner.txt so the joke stays editable without
touching the code.

Usage:
    python3 main.py            print the excuse
    python3 main.py --about    say who is (not) apologising
"""

import argparse
from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")

# The brief caps the excuse at 100 characters, so refuse to print a
# line that breaks the rule instead of silently entering an invalid one.
MAX_CHARS = 100


def load_excuse() -> str:
    """Read the excuse line, stripped of surrounding whitespace."""
    line = LINE_FILE.read_text(encoding="utf-8").strip()
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    return line


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="The alarm clock's funniest excuse, in one line."
    )
    parser.add_argument(
        "--about",
        action="store_true",
        help="explain who is apologising (spoiler: the clock, not you)",
    )
    parser.add_argument(
        "--count",
        action="store_true",
        help="print the excuse followed by its character count",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.about:
        print("An alarm clock, apologising for oversleeping. Yes, really.")
        return
    excuse = load_excuse()
    if args.count:
        print(f"{excuse} ({len(excuse)} chars)")
        return
    print(excuse)


if __name__ == "__main__":
    main()
