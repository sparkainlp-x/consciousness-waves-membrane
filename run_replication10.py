# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the 10-seed replication suite (PREREG_REPLICATION10.md) and
tee the output to results_replication10_raw.txt next to this file.

Usage: python3 run_replication10.py   (from the package directory)
Takes ~3-5 minutes. Run in the background.
"""

import sys

from replication10 import main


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
    with open("results_replication10_raw.txt", "w") as fh:
        old = sys.stdout
        sys.stdout = _Tee(old, fh)
        try:
            main()
        finally:
            sys.stdout = old
    print("raw output also written to results_replication10_raw.txt")
