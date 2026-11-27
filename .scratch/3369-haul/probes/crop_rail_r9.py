"""Crop the handrail's lower end in r9 so a human can judge whether the rail lands on the newel.

    .venv/bin/python .scratch/3369-haul/look/crop_rail_r9.py
"""
from pathlib import Path

from PIL import Image

HERE = Path("/mnt/d/vibe/learn_draw/.scratch/3369-haul")
src = Image.open(HERE / "evidence/r9/artwork.png").convert("RGB")
for name, box, z in (("rail-end", (330, 400, 430, 520), 5), ("rail-full", (110, 270, 470, 640), 2)):
    crop = src.crop(box)
    crop = crop.resize((crop.width * z, crop.height * z), Image.NEAREST)
    out = HERE / "look/r9final" / f"{name}.png"
    crop.save(out)
    print(out, crop.size)
