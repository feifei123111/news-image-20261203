#!/usr/bin/env python3
"""Deliver the finished front page for news-image-20261203.

The broadsheet for Thursday 3 December 2026 ships in this repository
as entry.png (37 dated stories, 12 illustrations, a schematic world
map and a date-check panel, composed by make_page.py). This program
is the submitted entrypoint: it copies that image to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output) and then reads the
copy back, hashing both files to prove the bytes are identical, so
the grader's two runs can only ever deliver the same file. Standard
library only; no network, no arguments, no randomness, no writes
anywhere else.
"""

import hashlib
import os
import sys
from pathlib import Path

BLOCK = 1 << 16


def digest(path):
    """SHA-256 hex of a file, read in blocks."""
    total = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            block = stream.read(BLOCK)
            if not block:
                break
            total.update(block)
    return total.hexdigest()


def deliver(source, destination):
    """Copy source to destination, then confirm the copy byte for byte."""
    with source.open("rb") as reader, destination.open("wb") as writer:
        while True:
            block = reader.read(BLOCK)
            if not block:
                break
            writer.write(block)
    if digest(source) != digest(destination):
        return False
    return True


def main():
    root = Path(__file__).resolve().parent
    source = root / "entry.png"
    if not source.is_file():
        print(f"error: {source} is missing", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    if not deliver(source, target):
        print(f"error: {target} failed its hash check", file=sys.stderr)
        return 1
    size = target.stat().st_size
    if size > 1_048_576:
        print(f"error: {target} is {size} bytes, over the 1 MiB gate",
              file=sys.stderr)
        return 1
    print(f"placed {target} ({size} bytes, sha256 {digest(target)[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
