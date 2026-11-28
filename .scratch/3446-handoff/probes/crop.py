#!/usr/bin/env python3
"""Crop and magnify a PNG with NEAREST, and optionally grid it.

    python probes/crop.py SRC OUT x0 y0 x1 y1 ZOOM [GRID]
"""
import sys
from PIL import Image, ImageDraw

src, out = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = (int(v) for v in sys.argv[3:7])
zoom = int(sys.argv[7]) if len(sys.argv) > 7 else 1
grid = int(sys.argv[8]) if len(sys.argv) > 8 else 0

im = Image.open(src).convert("RGB").crop((x0, y0, x1, y1))
if zoom > 1:
    im = im.resize((im.width * zoom, im.height * zoom), Image.NEAREST)
if grid:
    d = ImageDraw.Draw(im)
    for gx in range(0, x1 - x0, grid):
        d.line([(gx * zoom, 0), (gx * zoom, im.height)], fill=(0, 255, 0), width=1)
    for gy in range(0, y1 - y0, grid):
        d.line([(0, gy * zoom), (im.width, gy * zoom)], fill=(0, 255, 0), width=1)
im.save(out)
print(out, im.size)
