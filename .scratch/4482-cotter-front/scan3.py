"""Throwaway scan #3 for #4482 (writes only to a temp dir).

Scan #2 found that giving the blade depth toward the viewer (candidate D) merges the
cotter into ONE front-most segment -- but it also raises the leg occlusion from
3779 to 6002 px, because the widened blade now paints over more of the legs.

This scan looks for a variant that satisfies BOTH goals:
  (1) cotter front-most pixels form 1 segment
  (2) legs painted-over px is LOWER than the delivered 3779

Depth is front-positive: depth = (-x*sin yaw + y*cos yaw)*cos pitch + z*sin pitch,
so +y and +z are toward the viewer.

usage: scan3.py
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


def drop_cotter_but(spec, keep):
    out = copy.deepcopy(spec)
    for label in COTTER:
        if label not in keep:
            out["parts"]["cotter"]["boxes"].pop(label, None)
    return out


def drop_parts(spec, drop):
    out = copy.deepcopy(spec)
    for part, labels in drop.items():
        for label in labels:
            out["parts"][part]["boxes"].pop(label, None)
        if not out["parts"][part]["boxes"]:
            out["parts"].pop(part)
    return out


def report(work, spec, tag):
    full = render(work, f"{tag}-full", spec)
    front = np.abs(full - render(work, f"{tag}-nocotter",
                                 drop_parts(spec, {"cotter": COTTER}))).max(axis=2) >= VIS
    segs = [s for s in components(front) if s >= MIN_PX]

    legs = ["leg_up", "leg_dn"]
    legs_alone = drop_parts(drop_cotter_but(spec, legs), OTHERS)
    legs_png = render(work, f"{tag}-legsonly", legs_alone)
    footprint = np.abs(legs_png - BG).max(axis=2) > 20
    without_legs = drop_parts(spec, {"cotter": legs})
    legs_front = np.abs(full - render(work, f"{tag}-nolegs", without_legs)).max(axis=2) >= VIS
    hidden = int((footprint & ~legs_front).sum())
    print(f"{tag:44s} segs={len(segs)} sizes={segs} legs_hidden={hidden}")
    return len(segs), hidden


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    work = Path(tempfile.mkdtemp(prefix="4482-scan3."))
    print(f"{'baseline':44s} (delivered)")
    report(work, base, "baseline")

    cands = []

    # P: legs brought to the near face and running axially, blade left as is
    p = copy.deepcopy(base)
    p["parts"]["cotter"]["boxes"]["leg_up"]["at"] = [-40, 9.5, 2.5]
    p["parts"]["cotter"]["boxes"]["leg_dn"]["at"] = [-40, 9.5, -9.5]
    cands.append(("P legs on near face (y+), blade unchanged", p))

    # Q: P + blade given depth toward the viewer
    q = copy.deepcopy(p)
    q["parts"]["cotter"]["boxes"]["blade"]["at"] = [-38, -2.5, -19.5]
    q["parts"]["cotter"]["boxes"]["blade"]["size"] = [4, 16.5, 39]
    cands.append(("Q P + blade depth (D)", q))

    # R: legs on near face, blade shortened in z so it does not reach the legs' band
    r = copy.deepcopy(p)
    r["parts"]["cotter"]["boxes"]["blade"]["at"] = [-38, -2.5, -9.5]
    r["parts"]["cotter"]["boxes"]["blade"]["size"] = [4, 5, 19]
    cands.append(("R P + blade z trimmed to +/-9.5", r))

    # S: single near-side leg pair standing proud, blade behind, legs longer
    s = copy.deepcopy(base)
    s["parts"]["cotter"]["boxes"]["leg_up"]["at"] = [-40, 6.5, 4.5]
    s["parts"]["cotter"]["boxes"]["leg_dn"]["at"] = [-40, 6.5, -11.5]
    s["parts"]["cotter"]["boxes"]["blade"]["at"] = [-38, -8.0, -19.5]
    s["parts"]["cotter"]["boxes"]["blade"]["size"] = [4, 5, 39]
    cands.append(("S legs proud on near side, blade pulled back", s))

    for name, spec in cands:
        report(work, spec, name.split()[0] + "-" + name.split()[1])


if __name__ == "__main__":
    main()
