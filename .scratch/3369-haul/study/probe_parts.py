#!/usr/bin/env python3
"""Which pieces actually SURVIVE at each grip, and how much of each.

    .venv/bin/python study/probe_parts.py

Why this exists. I spent a while reading tones off the PNG to work out why A's hand is 94 px
while the fragment's is 1041 px, and tones cannot answer it: SKIN's shade cell, the knuckle bands
and the thumb are all warm browns within a few units of each other, so a pixel census smears the
hand across four tones and says nothing about occlusion. The depth engine already knows the answer
exactly -- it computes what is visible per piece -- so ask it directly instead of reverse-engineering
it out of antialiased colour.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLICE = HERE.parent
sys.path.insert(0, str(SLICE))
sys.path.insert(0, str(SLICE / "vendor"))
sys.dont_write_bytecode = True

from vector_visibility import visible_regions  # noqa: E402

# build-haul.py has a dash in its filename, so it cannot be `import`ed by name. Loading it by path
# is also the honest thing: this probe must build exactly the picture the entry point builds, not a
# re-typed copy of its assembly order that can drift away from it.
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("build_haul", SLICE / "build-haul.py")
build_haul_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_haul_mod)

# paper bboxes that isolate each grip, from the r9 render measurements
BOX = {"a": (92, 235, 132, 292), "b": (390, 350, 442, 400)}


def shoelace(pts):
    pts = list(pts)
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2.0


def parse_path_px(d):
    """Area in PIXELS^2 of an SVG path 'M x y L x y ... Z' (the engine emits only M/L/Z)."""
    nums = []
    tok = ""
    for ch in d.replace("M", " ").replace("L", " ").replace("Z", " "):
        if ch in " ,":
            if tok:
                nums.append(float(tok))
                tok = ""
        else:
            tok += ch
    if tok:
        nums.append(float(tok))
    pts = [(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]
    return shoelace(pts) if len(pts) >= 3 else 0.0


def main():
    cel, a_arms, b_arms = build_haul_mod.assemble()
    per = {}
    for path, colour, part in visible_regions(cel.faces):
        area = parse_path_px(path)
        per[part] = per.get(part, 0.0) + area
    print(f"{len(per)} visible parts, total visible area {sum(per.values()):.0f} px^2\n")
    for tag in ("a", "b"):
        x0, y0, x1, y1 = BOX[tag]
        print(f"== grip {tag.upper()}  paper x {x0}-{x1} y {y0}-{y1}")
        mine = {k: v for k, v in per.items() if k.startswith(tag + "-")}
        for k in sorted(mine, key=lambda k: -mine[k]):
            print(f"   {k:24s} {mine[k]:9.1f} px^2")
        hand = sum(v for k, v in mine.items() if "hand" in k)
        bands = sum(v for k, v in mine.items()
                    if k.endswith(("-knuckle-band", "-knuckles", "-thumb", "-nail")))
        print(f"   --- hand pieces total {hand:.0f} px^2, detail pieces {bands:.0f} px^2")
        print(f"   --- hand is {100.0 * hand / max(bands + hand, 1e-9):.0f}% of the hand+detail mass")


if __name__ == "__main__":
    main()
