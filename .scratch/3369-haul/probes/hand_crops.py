"""Crop the two grips out of the shipped frame at 8x, for the README and for anyone judging the grip.

    .venv/bin/python .scratch/3369-haul/probes/hand_crops.py

Reads only evidence/r9/artwork.png; writes only hand-notes/ beside it. The crops are NEAREST so no
resampling invents an edge that is not in the file.
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent.parent
src = Image.open(HERE / "evidence/r9/artwork.png").convert("RGB")
out = HERE / "hand-notes"
out.mkdir(exist_ok=True)
for name, box in (("handA-8x", (88, 228, 148, 288)), ("handB-8x", (386, 340, 446, 400))):
    c = src.crop(box)
    c = c.resize((c.width * 8, c.height * 8), Image.NEAREST)
    c.save(out / f"{name}.png")
    print(out / f"{name}.png", c.size)
