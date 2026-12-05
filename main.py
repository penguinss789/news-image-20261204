#!/usr/bin/env python3
"""news-image-20261204 entry (Python 3.13, standard library only).

The image is entry.png beside this file; the program copies it to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR when set, for local runs).
It also reports, on stderr, any gate limit the picture is past, like
the kit's starter main.ts does -- the gate itself still decides.

The picture was drawn by render.py (Pillow, build machine only) from
the verified 4 December 2026 stories listed in stories.md. This file
is the whole program: copying one file is deterministic, so both
grader runs write the same bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(data):
    """(width, height) from a PNG's IHDR, or None when it is not a PNG."""
    if (len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n"
            and data[12:16] == b"IHDR"):
        width, height = struct.unpack(">II", data[16:24])
        return width, height
    return None


def main():
    data = SRC.read_bytes()
    size = png_size(data)
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(
            f"picture cap: entry.png is {len(data):,} bytes "
            f"(max {MAX_BYTES:,})")
    if size is None:
        problems.append(
            "picture: entry.png is neither a PNG nor a JPEG whose size "
            "can be read (by its first bytes, whatever its name says)")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        problems.append(
            f"picture cap: entry.png is {size[0]}x{size[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    facts = (f"{len(data):,} bytes"
             + (f", {size[0]}x{size[1]} pixels" if size else ""))
    if problems:
        print(f"main.py: copied entry.png ({facts}), but the gate refuses "
              f"it ({len(problems)} reason{'s' if len(problems) != 1 else ''}):",
              file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
    else:
        print(f"main.py: copied entry.png ({facts}) to {OUT}")


if __name__ == "__main__":
    main()
