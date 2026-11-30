"""Measure, on the rendered 1:1 PNG, the screen gap between the shaft's visible
end and each brass flange -- the number both blind readers reported.

The renderer is flat-shaded: every face is one exact RGB value, a fixed tone
multiple of the part's fill. Steel #cdd7d9 and the background #e5ebec differ by
only ~9% in luminance, so matching by hue fails; instead we predict every exact
face colour from the study and match exactly.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _repo; _repo.add_to_path()
import assemble

yaml_path = Path(sys.argv[1])
png_path = Path(sys.argv[2])
spec = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))

# Predicted exact colours per material, from the compiler's own tone table.
def tones(fill):
    rgb = tuple(int(fill[i:i + 2], 16) for i in (1, 3, 5))
    out = set()
    for _, tone in assemble.FACES:
        out.add(tuple(round(c * tone) for c in rgb))
    return out

steel = tones(spec["parts"]["pin"]["boxes"]["shaft"]["fill"])
brass = tones(spec["parts"]["pin"]["boxes"]["flange_left"]["fill"])
bg = tones(spec["background"]) | {tuple(int(spec["background"][i:i + 2], 16) for i in (1, 3, 5))}
print("steel tones:", sorted(steel))
print("brass tones:", sorted(brass))

im = np.asarray(Image.open(png_path).convert("RGB")).astype(np.uint8)
h, w, _ = im.shape
flat = im.reshape(-1, 3)

def exact(mask_set):
    keep = np.zeros(len(flat), bool)
    for c in mask_set:
        keep |= (flat == np.array(c, np.uint8)).all(axis=1)
    return keep.reshape(h, w)

steel_m = exact(steel - bg)
brass_m = exact(brass - bg)
print(f"steel px={steel_m.sum()}  brass px={brass_m.sum()}")

crowd = steel_m.sum(axis=1)
row = int(np.argmax(crowd))
print(f"shaft row y={row} with {crowd[row]} steel px")


def runs(m):
    out, start = [], None
    for x in range(w):
        if m[x] and start is None:
            start = x
        elif not m[x] and start is not None:
            out.append((start, x - 1)); start = None
    if start is not None:
        out.append((start, w - 1))
    return [(a, b) for a, b in out if b - a >= 2]


s_runs, b_runs = runs(steel_m[row]), runs(brass_m[row])
print("steel runs:", s_runs)
print("brass runs:", b_runs)
body = max(s_runs, key=lambda t: t[1] - t[0])
print(f"\nshaft visible body x[{body[0]},{body[1]}] = {body[1] - body[0] + 1} px")
for label, sel in (("left", lambda t: t[1] < body[0]), ("right", lambda t: t[0] > body[1])):
    cand = [t for t in b_runs if sel(t)]
    if not cand:
        print(f"{label}: no brass on the shaft row")
        continue
    f = max(cand, key=lambda t: t[1] - t[0])
    gap = body[0] - f[1] - 1 if label == "left" else f[0] - body[1] - 1
    print(f"{label} brass x[{f[0]},{f[1]}] -> screen gap to shaft end = {gap} px")
