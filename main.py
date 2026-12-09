"""Duskline Hotfix — Friday 5 PM Hotfix (make.fun one-liner bounty).

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a real git
commit subject for a Friday 5pm production hotfix. It names what broke
(the checkout crash) and that it is fixed, and the humour comes from
the timing itself — the weekend starts now.
"""

import os
import re
from pathlib import Path

LINE = "Fix Friday 5pm checkout crash; weekend starts now"


def normalize(line: str) -> str:
    """Collapse stray whitespace to single spaces and strip the ends."""
    return re.sub(r"\s+", " ", line).strip()


def main() -> None:
    line = normalize(LINE)
    # Validate before writing: exactly one line, no newline inside,
    # no trailing whitespace, and the exact entry text we intend.
    assert line == LINE, "normalized line differs from the entry line"
    assert "\n" not in line and "\r" not in line
    assert line == line.strip() and len(line) == 49
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    # Output file ends with exactly one trailing newline.
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
