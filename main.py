#!/usr/bin/env python3
"""Entry program for the news-image-20261129 bounty.

The image is pre-rendered (see README.md): this program only copies the
bundled entry.png to the output directory the harness requests.

Usage:
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py

Writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Standard library only. No network, no randomness: two runs write
byte-identical files.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print("wrote %s (%d bytes)" % (target, target.stat().st_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
