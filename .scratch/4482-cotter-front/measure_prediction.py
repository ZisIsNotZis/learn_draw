"""Measure the numbers #4482's preregistration will predict (#4482, throwaway).

For the delivered study (baseline) and for candidate D it reports:
  * cotter front-most pixels, and how many >=50 px segments they form
  * legs footprint, legs front-most, and how many leg pixels the BLADE paints over

Blade-over-legs is measured by rendering (legs only) and (legs + blade) and diffing:
a pixel counts as blade-covered when it is part of the legs' footprint but the
legs+blade render differs from legs-alone there by >= 8 per channel.

usage: measure_prediction.py
"""
import copy
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

REPO = Path(__file__).resolve().parents[2]
PKG = REPO / ".scratch/4444-keeper"
SRC = PKG / "art/keeper.yaml"
PY = sys.executable
BG = np.array([0xE9, 0xED, 0xEF])
VIS = 8.0
MIN_PX = 50
COTTER = ["blade", "leg_up", "leg_dn"]
OTHERS = {"pin": ["head", "shaft"], "nut": ["body"]}


def render(work, tag, spec):
    yml, svg, png = work / f"{tag}.yaml", work / f"{tag}.svg", work / f"{tag}.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=True), encoding="utf-8")
    subprocess.run([PY, "scripts/draw.py", "assemble", str(yml), "-o", str(svg)],
                   cwd=REPO, check=True, capture_output=True)
    subprocess.run([PY, "scripts/draw.py", "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=REPO, check=True, capture_output=True)
    return np.asarray(Image.open(png).convert("RGB")).astype(int)


def drop_cotter_but(spec, keep):
    out = copy.deepcopy(spec)
    boxes = out["parts"]["cotter"]["boxes"]
    for label in COTTER:
        if label not in keep:
            boxes.pop(label, None)
    return out


def drop_parts(spec, drop):
    out = copy.deepcopy(spec)
    for part, labels in drop.items():
        for label in labels:
            out["parts"][part]["boxes"].pop(label, None)
        if not out["parts"][part]["boxes"]:
            out["parts"].pop(part)
    return out


def components(mask):
    h, w = mask.shape
    seen = np.zeros_like(mask, dtype=bool)
    sizes = []
    ys, xs = np.nonzero(mask)
    for y0, x0 in zip(ys, xs):
        if seen[y0, x0]:
            continue
        stack, size = [(y0, x0)], 0
        seen[y0, x0] = True
        while stack:
            y, x = stack.pop()
            size += 1
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
        sizes.append(size)
    return sorted(sizes, reverse=True)


def report(work, spec, tag):
    full = render(work, f"{tag}-full", spec)

    without_cotter = drop_parts(spec, {"cotter": COTTER})
    front = np.abs(full - render(work, f"{tag}-nocotter", without_cotter)).max(axis=2) >= VIS
    sizes = [s for s in components(front) if s >= MIN_PX]

    legs = ["leg_up", "leg_dn"]
    legs_alone = drop_parts(drop_cotter_but(spec, legs), OTHERS)
    legs_png = render(work, f"{tag}-legsonly", legs_alone)
    footprint = np.abs(legs_png - BG).max(axis=2) > 20

    with_blade = copy.deepcopy(legs_alone)
    with_blade["parts"]["cotter"]["boxes"]["blade"] = \
        copy.deepcopy(spec["parts"]["cotter"]["boxes"]["blade"])
    blade_png = render(work, f"{tag}-legsblade", with_blade)
    blade_covers = footprint & (np.abs(legs_png - blade_png).max(axis=2) >= VIS)

    without_legs = drop_parts(spec, {"cotter": legs})
    legs_front = np.abs(full - render(work, f"{tag}-nolegs", without_legs)).max(axis=2) >= VIS
    legs_hidden = footprint & ~legs_front

    print(f"--- {tag} ---")
    print(f"  cotter front-most px      : {int(front.sum())}")
    print(f"  cotter segments (>=50 px) : {len(sizes)}  {sizes}")
    print(f"  legs footprint px         : {int(footprint.sum())}")
    print(f"  legs painted over px      : {int(legs_hidden.sum())}")
    print(f"  legs covered by BLADE px  : {int(blade_covers.sum())}")


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    work = Path(tempfile.mkdtemp(prefix="4482-pred."))
    report(work, base, "baseline (delivered)")

    d = copy.deepcopy(base)
    d["parts"]["cotter"]["boxes"]["blade"]["at"] = [-38, -2.5, -19.5]
    d["parts"]["cotter"]["boxes"]["blade"]["size"] = [4, 16.5, 39]
    report(work, d, "candidate D (blade near face toward viewer)")


if __name__ == "__main__":
    main()
