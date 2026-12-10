#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one original expired-session notice to
$MAKEFUN_OUTPUT_DIR/entry.txt: 92 characters, UTF-8, one line,
no trailing newline. Stdlib only, deterministic.

The line puts the login instruction first so the punchline lands
on the final word: of everything the user typed, the site saved
only the message announcing the loss.
"""

import os

SETUP = "Please log in again: your session expired, and of all your work, "
PUNCHLINE = "we saved only this message."
LINE = SETUP + PUNCHLINE


def main() -> None:
    assert len(LINE) == 92, "line must be exactly 92 characters"
    assert "\n" not in LINE and LINE.strip(), "one non-empty line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)
    os.chmod(out_dir, 0o755)
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "read-back must match exactly"


if __name__ == "__main__":
    main()
