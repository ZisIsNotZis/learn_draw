"""Throwaway scan for the #4482 prereg (writes only to a temp dir).

The question: which SINGLE change makes the cotter's front-most pixels form one
connected segment instead of two, without breaking gate 3's assertions?

Each candidate is built by editing a copy of the delivered YAML in a temp dir.
The delivered .scratch/4444-keeper/art/keeper.yaml is only read.

usage: scan.py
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


def measure(work, spec, tag):
    full = render(work, f"{tag}-full", spec)
    without = copy.deepcopy(spec)
    without["parts"].pop("cotter", None)
    gone = render(work, f"{tag}-nocotter", without)
    front = np.abs(full - gone).max(axis=2) >= VIS
    big = [s for s in components(front) if s >= MIN_PX]
    return int(front.sum()), len(big), big


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    work = Path(tempfile.mkdtemp(prefix="4482-scan."))

    cands = {}

    # A: legs start exactly at the blade's outer z end (blade z +/-19.5)
    a = copy.deepcopy(base)
    a["parts"]["cotter"]["boxes"]["leg_up"]["at"] = [-40, -2.5, 19.5]
    a["parts"]["cotter"]["boxes"]["leg_dn"]["at"] = [-40, -2.5, -26.5]
    cands["A legs outside blade z"] = a

    # B: widen the blade in y so its near face is in front of the nut's (y -14..2.5)
    b = copy.deepcopy(base)
    b["parts"]["cotter"]["boxes"]["blade"]["at"] = [-38, -14, -19.5]
    b["parts"]["cotter"]["boxes"]["blade"]["size"] = [4, 16.5, 39]
    cands["B blade spans y toward viewer"] = b

    # C: A + B together
    c = copy.deepcopy(b)
    c["parts"]["cotter"]["boxes"]["leg_up"]["at"] = [-40, -2.5, 19.5]
    c["parts"]["cotter"]["boxes"]["leg_dn"]["at"] = [-40, -2.5, -26.5]
    cands["C both A and B"] = c

    print(f"{'candidate':32s} {'front px':>9s} {'segments':>9s}  sizes")
    for name, spec in cands.items():
        px, n, sizes = measure(work, spec, name.split()[0])
        print(f"{name:32s} {px:9d} {n:9d}  {sizes}")


if __name__ == "__main__":
    main()
