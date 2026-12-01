"""Funniest One-Line Programmer Horoscope.

Writes a single horoscope line (under 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline.
Standard library only.
"""

import os
import sys

LINE = (
    "Scorpio: your tech debt finally files for bankruptcy \u2014 "
    "today your rubber duck testifies against you in standup."
)

MAX_LENGTH = 159


def main() -> int:
    if len(LINE) > MAX_LENGTH:
        print(
            f"error: line is {len(LINE)} characters, over the "
            f"{MAX_LENGTH} limit",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
