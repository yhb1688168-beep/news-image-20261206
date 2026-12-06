#!/usr/bin/env python3
"""Entry program for the 6 December 2026 world-news image.

The picture lives beside this file as entry.png; this program places a copy
of it at the grader's output path so the judge sees exactly those bytes.

It needs nothing but the standard library and touches no network. Running it
twice writes the same bytes both times.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output, so a local
run looks like:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
BYTE_CAP = 1_048_576


def place_image() -> Path:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"

    blob = source.read_bytes()
    if not blob.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a PNG file")
    if len(blob) > BYTE_CAP:
        raise SystemExit(f"entry.png is {len(blob)} bytes, over the 1 MiB cap")
    target.write_bytes(blob)
    return target


if __name__ == "__main__":
    placed = place_image()
    print(f"wrote {placed} ({placed.stat().st_size} bytes)", file=sys.stderr)
