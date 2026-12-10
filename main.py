#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line -- the expired-session notice, rewritten to be
as funny and as painful as possible -- to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Your session has expired. Good news: it remembered your cookie "
    "preferences, your dark mode, and your font size. Bad news: the "
    "essay, the essay, the entire essay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be exactly one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    # Read it back: the file the judge sees must be byte-identical to the
    # line above, exactly one line, still inside the 199-character gate.
    written = out.read_text(encoding="utf-8")
    assert written == LINE, "round-trip mismatch"
    assert 1 <= len(written) <= 199 and "\n" not in written
    print(f"{LINE} ({len(written)} chars)")


if __name__ == "__main__":
    main()
