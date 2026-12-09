"""Duskline Hotfix — Friday 5 PM Hotfix (make.fun one-liner bounty).

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a real git
commit subject for a Friday 5pm production hotfix. It names what broke
(the checkout crash) and that it is fixed, and the humour comes from
the timing itself — the weekend starts now.
"""

import os
from pathlib import Path

LINE = "Fix Friday 5pm checkout crash; weekend starts now"


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
