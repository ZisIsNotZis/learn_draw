"""Prove that the pen comparison preserves all rendered surfaces."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from PIL import Image, ImageChops

root = Path(sys.argv[1])
art = Path(".scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg")
control = root / "hipgrain/check1"
for name in ("rollpalm", "foldthumb", "cuppalm", "thenar", "softgrip"):
    stage = root / name
    assert not (stage / "image.jpg").exists()
    for i in range(1, 4):
        crop = f"region-{i}.png"
        assert (stage / "check1" / crop).read_bytes() == (control / crop).read_bytes()
    with Image.open(control / "draft-fullres.png") as before, Image.open(
            stage / "check1/draft-fullres.png") as after:
        box = ImageChops.difference(before.convert("RGB"), after.convert("RGB")).getbbox()
        print(name, box)
        x, y, u, v = box
        assert 710 <= x < u <= 950 and 730 <= y < v <= 970

def nodes(name):
    return [n.attrib for n in ET.parse(root / name / art).iter()]

old, new = nodes("thenar"), nodes("softgrip")
banks = tuple(f"A-finger-{i}-side{side}-" for i in range(1, 5)
              for side in (0, -1) if (i, side) not in ((1, 0), (4, -1)))
removed = [n for n in old if n.get("id", "").startswith(banks)]
assert removed and all(n.get("stroke-width") for n in removed)
assert [n for n in old if n not in removed] == new
print("Removed outline fragments", [n["id"] for n in removed])
