"""Baseline measurement for the #4482 slice (throws away; writes only to a temp dir).

Answers one question about the DELIVERED art that #4444's own numbers do not:
the cotter's front-most pixels are split into how many segments, and how big is
the largest one?

Method (same traps as #4444's probes, see its RESULT §10):
  * front-most = remove the whole cotter, diff against the delivered render with a
    >= 8 per-channel threshold. Exact-fill counting counts one FACE, not the part.
  * segments = 8-connected components of that front-most mask, counting only
    components of >= 50 px so antialiasing specks do not inflate the count.

usage: measure_baseline.py
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

REPO = Path(__file__).resolve().parents[2]
YAML = REPO / ".scratch/4444-keeper/art/keeper.yaml"
PY = sys.executable
VIS = 8.0
MIN_PX = 50
COTTER = ["blade", "leg_up", "leg_dn"]


def render(work, tag, drop_cotter):
    spec = yaml.safe_load(YAML.read_text(encoding="utf-8"))
    if drop_cotter:
        spec["parts"].pop("cotter", None)
    yml, svg, png = work / f"{tag}.yaml", work / f"{tag}.svg", work / f"{tag}.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=True), encoding="utf-8")
    subprocess.run([PY, "scripts/draw.py", "assemble", str(yml), "-o", str(svg)],
                   cwd=REPO, check=True, capture_output=True)
    subprocess.run([PY, "scripts/draw.py", "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=REPO, check=True, capture_output=True)
    return np.asarray(Image.open(png).convert("RGB")).astype(int)


def components(mask):
    """8-connected components via iterative flood fill (no scipy dependency)."""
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


def main():
    work = Path(tempfile.mkdtemp(prefix="4482-baseline."))
    full = render(work, "full", drop_cotter=False)
    without = render(work, "without-cotter", drop_cotter=True)
    front = np.abs(full - without).max(axis=2) >= VIS
    sizes = components(front)
    big = [s for s in sizes if s >= MIN_PX]
    print(f"cotter front-most pixels: {int(front.sum())}")
    print(f"8-connected components (all): {len(sizes)}")
    print(f"components >= {MIN_PX} px: {len(big)}  sizes: {big}")
    print(f"largest: {big[0] if big else 0}")
    print(f"BASELINE_SEGMENTS={len(big)}")


if __name__ == "__main__":
    main()
