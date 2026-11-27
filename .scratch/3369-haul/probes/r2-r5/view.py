#!/usr/bin/env python3
"""Crop and magnify part of a render, so a detail can be judged at 1:1 and above.

    .venv/bin/python .scratch/3369-haul/view.py SRC OUT x0 y0 x1 y1 [ZOOM]

The one thing this host lacks is `scripts/draw check` (it needs Chrome), so this is the look-loop
used for this frame. It reads only the PNG named and writes only where told.
"""
import sys
from pathlib import Path

from PIL import Image


def main(argv):
    if len(argv) not in (7, 8):
        raise SystemExit(__doc__.strip().splitlines()[2])
    src, out = Path(argv[1]), Path(argv[2])
    x0, y0, x1, y1 = (int(v) for v in argv[3:7])
    zoom = float(argv[7]) if len(argv) == 8 else 1.0
    im = Image.open(src).convert("RGB").crop((x0, y0, x1, y1))
    if zoom != 1.0:
        im = im.resize((int(im.width * zoom), int(im.height * zoom)), Image.NEAREST)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out)
    print(f"{out} {im.width}x{im.height} from ({x0},{y0})-({x1},{y1}) x{zoom}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
