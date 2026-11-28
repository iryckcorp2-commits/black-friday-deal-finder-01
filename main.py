#!/usr/bin/env python3
"""Black Friday Deal Finder 2026 - static site entry.
Copies the deal-finder site (index.html) to the output directory.
Stdlib only. No network access.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "index.html")
OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "index.html")


def main():
    if not os.path.isfile(SRC):
        print("index.html not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    size = os.path.getsize(OUT)
    print(f"Black Friday Deal Finder 2026: copied index.html ({size} bytes) to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
