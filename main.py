#!/usr/bin/env python3
"""Emit the expired-session one-liner for the make.fun bounty.

The notice leads with the re-login instruction so the sting lands
last: everything typed is gone, yet the announcement survived.
Output is a single UTF-8 line in entry.txt, no trailing newline.
"""

import os

OPENING = "Please log in again: your session expired, "
CLOSING = "and of all your work, we saved only this message."
NOTICE = OPENING + CLOSING


def emit() -> None:
    if len(NOTICE) != 92 or "\n" in NOTICE:
        raise ValueError("notice must be one 92-character line")
    # Only the file we create gets chmodded. The output directory
    # itself may be a root-owned mount in the grader, so touching
    # its mode would raise PermissionError and fail the run.
    os.umask(0o022)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(NOTICE)
    os.chmod(target, 0o644)
    with open(target, encoding="utf-8") as handle:
        if handle.read() != NOTICE:
            raise IOError("entry.txt read-back mismatch")


if __name__ == "__main__":
    emit()
