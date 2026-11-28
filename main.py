#!/usr/bin/env python3
"""One Word for the Boss — entry program (Python 3.13).

Writes one word describing the entrant's boss to
/output/entry.txt (UTF-8, 1-30 characters). No network access.
Output is a fixed string, so repeated runs are byte-identical.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py <path>          # writes to <path> instead (local check)
"""

import sys
from pathlib import Path

TEXT = "PizzaParty"


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
