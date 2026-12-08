# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the sustained-jump eureka experiment suite
(PREREG_SUSTAINED.md) and tee the output to
results_sustained_raw.txt next to this file.

Usage: python3 run_sustained.py   (from the package directory)
Takes ~6-8 minutes. Run in the background.
"""

import sys

from sustained import main


class _Tee:
    """Write to several file-like objects at once."""

    def __init__(self, *files):
        self.files = files

    def write(self, s):
        for f in self.files:
            f.write(s)

    def flush(self):
        for f in self.files:
            f.flush()


if __name__ == "__main__":
    with open("results_sustained_raw.txt", "w") as fh:
        old = sys.stdout
        sys.stdout = _Tee(old, fh)
        try:
            main()
        finally:
            sys.stdout = old
    print("raw output also written to results_sustained_raw.txt")
