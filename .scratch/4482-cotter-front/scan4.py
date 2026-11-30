"""Throwaway scan #4 for #4482 (writes only to a temp dir).

Candidate Q merged the cotter to one segment but is NOT physically admissible: its
legs sat at z(-9.5,-2.5) and z(2.5,9.5), while the shaft occupies z(-7,7). A cotter
leg cannot pass through the pin. Gate 3 still passed, because its "lies outside the
shaft" assertion only requires ONE END of the leg to be beyond the shaft's z range
(`lb[2][1] >= sb[2][1] or lb[2][0] <= sb[2][0]`) -- an overlap is tolerated.

This scan keeps the delivered z separation (legs at |z| 9.5..16.5, fully clear of
the shaft) and only moves the legs in +y (toward the viewer) while giving the blade a
near face. Every candidate here is admissible; the question is which one also merges
the cotter and lowers leg occlusion.

usage: scan4.py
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
SHAFT_Z = (-7.0, 7.0)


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


def admissible(spec):
    """A leg must be FULLY clear of the shaft in z (no interpenetration)."""
    shaft = spec["parts"]["pin"]["boxes"]["shaft"]
    sz = (shaft["at"][2], shaft["at"][2] + shaft["size"][2])
    for name in ("leg_up", "leg_dn"):
        b = spec["parts"]["cotter"]["boxes"][name]
        lz = (b["at"][2], b["at"][2] + b["size"][2])
        if not (lz[1] <= sz[0] or lz[0] >= sz[1]):
            return False, f"{name} z{lz} overlaps shaft z{sz}"
    return True, "legs fully clear of the shaft in z"


def report(work, spec, tag):
    ok, why = admissible(spec)
    full = render(work, f"{tag}-full", spec)
    front = np.abs(full - render(work, f"{tag}-nocotter",
                                 drop_parts(spec, {"cotter": COTTER}))).max(axis=2) >= VIS
    segs = [s for s in components(front) if s >= MIN_PX]

    legs = ["leg_up", "leg_dn"]
    legs_png = render(work, f"{tag}-legsonly", drop_parts(drop_cotter_but(spec, legs), OTHERS))
    footprint = np.abs(legs_png - BG).max(axis=2) > 20
    without_legs = drop_parts(spec, {"cotter": legs})
    legs_front = np.abs(full - render(work, f"{tag}-nolegs", without_legs)).max(axis=2) >= VIS
    hidden = int((footprint & ~legs_front).sum())
    print(f"{tag:34s} adm={'Y' if ok else 'N'} segs={len(segs)} sizes={segs} legs_hidden={hidden}")
    if not ok:
        print(f"{'':34s} -> {why}")
    return len(segs), hidden, ok


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    work = Path(tempfile.mkdtemp(prefix="4482-scan4."))
    report(work, base, "baseline (delivered)")

    for legy in (6.5, 9.5, 11.5):
        s = copy.deepcopy(base)
        b = s["parts"]["cotter"]["boxes"]
        b["leg_up"]["at"] = [-40, legy, 9.5]
        b["leg_dn"]["at"] = [-40, legy, -16.5]
        b["blade"]["at"] = [-38, -2.5, -19.5]
        b["blade"]["size"] = [4, legy + 7.0, 39]
        report(work, s, f"legs y={legy}, blade y to {legy + 4.5}")


if __name__ == "__main__":
    main()
