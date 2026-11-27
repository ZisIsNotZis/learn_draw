#!/usr/bin/env python3
"""Zoom the four places the r2 render is being judged on. Writes only into ./look/."""
import sys
from pathlib import Path
from PIL import Image

SRC = Path("evidence/r2/artwork.png")
OUT = Path("look")
OUT.mkdir(exist_ok=True)

BOXES = {
    "end-A": (60, 170, 200, 300, 4),      # load's upper-left end at A
    "end-B": (380, 290, 500, 400, 4),     # load's lower-right end
    "arm-B": (300, 280, 420, 400, 4),     # B's near arm + grip
    "grip-A": (70, 230, 160, 310, 6),     # A's hand on the edge
}

img = Image.open(SRC).convert("RGB")
print("source", SRC, img.size, SRC.stat().st_size, "bytes")

for name, (l, u, r, b, z) in BOXES.items():
    crop = img.crop((l, u, r, b))
    big = crop.resize((crop.width * z, crop.height * z), Image.NEAREST)
    p = OUT / f"{name}.png"
    big.save(p)
    print(f"{name:8s} box {l},{u},{r},{b} zoom {z}x -> {p} ({big.width}x{big.height})")
