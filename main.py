# SPDX-License-Identifier: MIT
"""What an Empty Coffee Cup Would Text You at 3 PM.

One text, at most 160 characters, in the mug's own voice: exact times,
one counted betrayal (the water bottle), and a single plea.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TEXT = (
    "3:04 PM. Empty since 12:07, and you've refilled that water bottle "
    "4 times. Four. I hold coffee, not grudges — but I'm learning. "
    "Refill me?"
)


def output_dir():
    """Resolve the output directory without trusting the cwd.

    The grader runs with cwd / and the repo at /bot, so paths come from
    MAKEFUN_OUTPUT_DIR when set, else the fixed /output mount, else a
    folder beside this file for local runs.
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
