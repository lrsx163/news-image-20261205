#!/usr/bin/env python3
"""Entry program for news-image-20261205 (Python 3.13, standard library only).

Copies the committed front-page image (entry.png beside this file) to
/output/entry.png. The copy is byte-for-byte, so both grader runs write
identical bytes. The output is chmodded 0644 so the grader, which
collects outputs as another user, can read it.

For local runs outside the grader container, MAKEFUN_OUTPUT_DIR stands
in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    if not SOURCE.is_file():
        print(f"main.py: {SOURCE.name} is missing beside main.py", file=sys.stderr)
        return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    dest = OUTPUT_DIR / "entry.png"
    shutil.copyfile(SOURCE, dest)
    os.chmod(dest, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
