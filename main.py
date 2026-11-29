"""THE WORLD TODAY — entrypoint for make.fun news-image-20261129.

The front page is drawn by draw.py (PIL) from 50 verified stories of
29 Nov 2026 — 10 regions, 14 fields, 15 drawn scenes, a numbered
1-50 world map, a UTC timeline and a DATE CHECK box — and saved as
entry.png next to this file. This entrypoint only checks that image
and hands it to the grader, unchanged.

Output directory, in order: a directory given on the command line,
then MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output.
Run it with: python3 main.py [output-dir]
"""

import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def fail(message):
    print("error:", message, file=sys.stderr)
    raise SystemExit(1)


def read_dimensions(data):
    """Return (width, height) from a PNG IHDR chunk, or None."""
    if len(data) < 33 or data[:8] != PNG_MAGIC:
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def check_image(path):
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        fail(f"{path.name} is {len(data)} bytes, over the 1 MiB cap")
    size = read_dimensions(data)
    if size is None:
        fail(f"{path.name} is not a readable PNG")
    if size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        fail(f"{path.name} is {size[0]}x{size[1]}, over 1024x1024")
    return data, size


def pick_output_dir():
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(key)
        if value:
            return Path(value)
    return Path("/output")


def run(argv):
    if not IMAGE.exists():
        fail("entry.png is missing — run python3 draw.py first")
    data, size = check_image(IMAGE)
    out_dir = Path(argv[1]) if len(argv) > 1 else pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    again = target.read_bytes()
    if again != data:
        fail("the copied file differs from entry.png")
    print(f"wrote {target} ({size[0]}x{size[1]}, {len(data)} bytes)")


if __name__ == "__main__":
    run(sys.argv)
