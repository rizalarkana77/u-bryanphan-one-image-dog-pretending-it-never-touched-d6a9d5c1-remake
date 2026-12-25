#!/usr/bin/env python3
"""The Interrogation: he never touched the cushion.

Entry for the make.fun competition
u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1
(remake).

The image (entry.png, shipped beside this script) puts a small
scruffy terrier in a dark interrogation room: paws flat on the
metal table, head turned pointedly away, guilty side-eye, a bead
of sweat on his forehead and a tuft of stuffing still stuck to
his chin. Across the table, under the hanging lamp, the evidence:
a teal sofa cushion ripped wide open, white stuffing spilling
everywhere, with a trail of fluff leading across the floor
straight to his chair. He never touched it. Obviously.

This script only validates the shipped image against the gate
(PNG or JPEG, 1024x1024, at most 1 MiB) and copies it to
$MAKEFUN_OUTPUT_DIR/entry.png, falling back to /output.
Python 3 standard library only; deterministic.
"""
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # 1 MiB gate
WIDTH = HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8\xff"


def png_size(data: bytes) -> tuple[int, int]:
    """Read width/height from the IHDR chunk (bytes 16..24)."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    return struct.unpack(">II", data[16:24])


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Walk JPEG segments to the start-of-frame marker."""
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("entry.png JPEG has no end marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("entry.png JPEG segment is malformed")
        marker = data[pos + 1]
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(
                ">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("entry.png JPEG has no frame marker")


def validate(data: bytes) -> str:
    """Enforce the gate; return the detected format name."""
    if not 0 < len(data) <= MAX_BYTES:
        raise ValueError(
            f"entry.png is {len(data)} bytes, gate is {MAX_BYTES}")
    if data.startswith(PNG_SIGNATURE):
        width, height, fmt = *png_size(data), "PNG"
    elif data.startswith(JPEG_SIGNATURE):
        width, height, fmt = *jpeg_size(data), "JPEG"
    else:
        raise ValueError("entry.png is neither PNG nor JPEG")
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(
            f"entry.png is {width}x{height}, gate is {WIDTH}x{HEIGHT}")
    return fmt


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    fmt = validate(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    # Both grader runs must write identical bytes; prove the copy
    # on disk matches the shipped image before reporting success.
    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
        raise ValueError("copied entry.png differs from the shipped image")
    print(f"wrote {target} ({len(data)} bytes, {WIDTH}x{HEIGHT} {fmt})")
    print(f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
