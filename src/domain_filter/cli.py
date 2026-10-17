"""``domain-filter``: preview the bypass flag that would be passed to Chromium."""

from __future__ import annotations

import os
import sys

from .filters import get_bypass_args


def _preview() -> None:
    (flag,) = get_bypass_args()
    patterns = flag.split("=", 1)[1].split(";")
    print(f"Total bypass patterns: {len(patterns)}")
    print("-" * 60)
    for pattern in patterns:
        print(pattern)
    print("-" * 60)
    print("Chrome flag:")
    print(flag)


def main() -> None:
    try:
        _preview()
        sys.stdout.flush()
    except BrokenPipeError:
        # Reader (e.g. `| head`) closed early. Point stdout at devnull so the
        # interpreter's exit-time flush doesn't raise a second time.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
