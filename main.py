#!/usr/bin/env python3
"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art (make.fun entry).

Writes one cozy storybook illustration to /output/entry.png: a tiny sleepy
owl barista in a cafe apron, one eye half-shut and feathers ruffled, nods
off on its stool while pouring steamed milk into an oversized ceramic mug,
and the hilariously crooked foam heart falls asleep too — one droopy lobe
with a closed eye mirroring the owl, zigzag milk trail, steam curling like
a pillow — while the cat customer points accusingly beside the empty tip
jar. The image asset (entry.png,
1024x1024 PNG) ships in this repo and is copied byte-for-byte after gate
checks. Self-contained: no network, no secrets.
"""

import hashlib
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET = HERE / "entry.png"
OUTPUT_PATH = Path("/output/entry.png")
MAX_BYTES = 1024 * 1024  # bounty gate: at most 1 MiB
EXPECTED_SIZE = (1024, 1024)  # bounty gate: exactly 1024x1024


def check_asset(path: Path) -> bytes:
    """Verify the shipped asset passes the bounty image gate."""
    if not path.is_file():
        raise SystemExit(f"missing entry image asset: {path}")
    data = path.read_bytes()
    if not 0 < len(data) <= MAX_BYTES:
        raise SystemExit(f"entry image must be at most 1 MiB, got {len(data)}")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry image must be a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit(f"entry image must be 1024x1024, got {width}x{height}")
    return data


def main() -> None:
    data = check_asset(ASSET)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write the exact bytes that passed the gate checks above, so the
    # output can never drift from the asset that was verified.
    OUTPUT_PATH.write_bytes(data)
    written = OUTPUT_PATH.read_bytes()
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        raise SystemExit("written entry.png differs from the checked asset")
    print(f"wrote {OUTPUT_PATH} ({len(written)} bytes, gate checks passed)")


if __name__ == "__main__":
    main()
