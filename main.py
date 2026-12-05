#!/usr/bin/env python3
"""Entry point: copy the rendered poster to /output/entry.png.

Usage: python3 main.py [output_dir]
The output directory defaults to /output and is created if needed.
Passing an explicit directory (as in the two-temp-dir byte-identical
check) writes entry.png there instead. The copy is a plain byte copy,
so repeated runs produce identical files.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "poster.png")
    if not os.path.isfile(src):
        raise SystemExit("poster.png not found next to main.py; "
                         "run render_poster.py first")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied", src, "->", dst, f"({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
