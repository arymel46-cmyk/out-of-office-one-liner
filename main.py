"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
Gate: 1-120 characters of UTF-8 text, a single line.
"""

import os
import sys

LINE = "I'm out until Monday \u2014 my inbox and I agreed to see other people for a week."


def _check(text: str) -> None:
    assert isinstance(text, str)
    assert 1 <= len(text) <= 120, f"length {len(text)} outside gate 1-120"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    # A real auto-reply states when its author is back.
    assert "Monday" in text, "entry must name the return day"


def main() -> None:
    _check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
    sys.exit(0)
