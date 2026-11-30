"""Throwaway scan #2 for #4482 (writes only to a temp dir).

Scan #1 showed that moving the legs outside the blade in z and widening the blade
in -y both leave the cotter in TWO front-most segments. This scan asks why, and
which variable actually governs it.

Depth is front-positive: depth = (-x*sin(yaw) + y*cos(yaw))*cos(pitch) + z*sin(pitch)
so +y and +z are toward the viewer and -x is away from it.

usage: scan2.py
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
SRC = REPO / ".scratch/4444-keeper/art/keeper.yaml"
PY = sys.executable
VIS = 8.0
MIN_PX = 50


def render(work, tag, spec):
    yml, svg, png = work / f"{tag}.yaml", work / f"{tag}.svg", work / f"{tag}.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=True), encoding="utf-8")
    subprocess.run([PY, "scripts/draw.py", "assemble", str(yml), "-o", str(svg)],
                   cwd=REPO, check=True, capture_output=True)
    subprocess.run([PY, "scripts/draw.py", "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=REPO, check=True, capture_output=True)
    return np.asarray(Image.open(png).convert("RGB")).astype(int)


def components(mask):
    h, w = mask.shape
    seen = np.zeros_like(mask, dtype=bool)
    sizes, boxes = [], []
    ys, xs = np.nonzero(mask)
    for y0, x0 in zip(ys, xs):
        if seen[y0, x0]:
            continue
        stack, size = [(y0, x0)], 0
        seen[y0, x0] = True
        pts = []
        while stack:
            y, x = stack.pop()
            size += 1
            pts.append((y, x))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
        if size >= MIN_PX:
            ys2 = [p[0] for p in pts]
            xs2 = [p[1] for p in pts]
            sizes.append(size)
            boxes.append((min(xs2), max(xs2), min(ys2), max(ys2)))
    order = sorted(range(len(sizes)), key=lambda i: -sizes[i])
    return [sizes[i] for i in order], [boxes[i] for i in order]


def measure(work, spec, tag):
    full = render(work, f"{tag}-full", spec)
    without = copy.deepcopy(spec)
    without["parts"].pop("cotter", None)
    gone = render(work, f"{tag}-nocotter", without)
    front = np.abs(full - gone).max(axis=2) >= VIS
    sizes, boxes = components(front)
    return int(front.sum()), sizes, boxes


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    work = Path(tempfile.mkdtemp(prefix="4482-scan2."))

    def variant(name, fn):
        spec = copy.deepcopy(base)
        fn(spec["parts"]["cotter"]["boxes"])
        return name, spec

    cands = []
    # D: blade extended toward the viewer in +y (the direction that increases depth)
    def d(b):
        b["blade"]["at"] = [-38, -2.5, -19.5]
        b["blade"]["size"] = [4, 16.5, 39]
    cands.append(variant("D blade +y 16.5 (toward viewer)", d))

    # E: D plus legs pinned to the blade's near face
    def e(b):
        d(b)
        b["leg_up"]["at"] = [-40, 11.5, 9.5]
        b["leg_dn"]["at"] = [-40, 11.5, -16.5]
    cands.append(variant("E D + legs moved to near face", e))

    # F: no nut at all (isolate whether the nut is what splits it)
    name, spec = variant("F blade only (diagnostic)", lambda b: None)
    spec_nut = copy.deepcopy(spec)
    spec_nut["parts"].pop("nut", None)
    cands.append(("F no nut (diagnostic)", spec_nut))

    # G: no shaft
    spec_shaft = copy.deepcopy(spec)
    spec_shaft["parts"]["pin"]["boxes"].pop("shaft", None)
    cands.append(("G no shaft (diagnostic)", spec_shaft))

    # H: nut and shaft both removed
    spec_both = copy.deepcopy(spec_nut)
    spec_both["parts"]["pin"]["boxes"].pop("shaft", None)
    cands.append(("H no nut, no shaft (diagnostic)", spec_both))

    print(f"{'candidate':36s} {'front':>6s} {'n':>2s}  sizes / boxes")
    for name, spec in cands:
        px, sizes, boxes = measure(work, spec, name.split()[0])
        detail = ", ".join(f"{s}@{bx}" for s, bx in zip(sizes[:3], boxes[:3]))
        print(f"{name:36s} {px:6d} {len(sizes):2d}  {detail}")


if __name__ == "__main__":
    main()
