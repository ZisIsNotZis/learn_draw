#!/usr/bin/env python3
"""Two more diagnostic crops of the delivered frame. Writes only into ./look/. Run look_r2.py first
if look/ is missing; this script does not rebuild anything."""
from pathlib import Path
from PIL import Image

SRC = Path("evidence/r2/artwork.png")
OUT = Path("look")
OUT.mkdir(exist_ok=True)

BOXES = {
    "wedge": (85, 260, 235, 350, 4),    # reader-d's "pale grey wedge" near the rail
    "A-body": (20, 40, 160, 500, 2),    # A whole, to judge the arm load read
    "B-body": (300, 200, 420, 700, 2),  # B whole
}

img = Image.open(SRC).convert("RGB")
for name, (l, u, r, b, z) in BOXES.items():
    crop = img.crop((l, u, r, b))
    big = crop.resize((crop.width * z, crop.height * z), Image.NEAREST)
    p = OUT / f"{name}.png"
    big.save(p)
    print(f"{name:8s} {l},{u},{r},{b} {z}x -> {p}")
