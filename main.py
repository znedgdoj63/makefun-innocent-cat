#!/usr/bin/env python3
"""Hand in the entry image for 'One Image: The Cat Who Definitely
Didn't Touch the Sofa'.

Copies the bundled cat.png to /output/entry.png.
"""

import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "cat.png"
OUTPUT = Path("/output/entry.png")

MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB
MAX_SIDE = 1024  # gate: at most 1024x1024


def check_gate(path: Path) -> None:
    """Fail loudly if the bundled image would miss the entry gate."""
    data = path.read_bytes()
    assert len(data) <= MAX_BYTES, f"{path} is {len(data)} bytes (> 1 MiB)"
    assert data[:8] == b"\x89PNG\r\n\x1a\n", f"{path} is not a PNG"
    width, height = struct.unpack(">II", data[16:24])  # PNG IHDR
    assert width <= MAX_SIDE and height <= MAX_SIDE, (
        f"{path} is {width}x{height} (> 1024x1024)"
    )


def main() -> None:
    check_gate(SOURCE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"Wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
