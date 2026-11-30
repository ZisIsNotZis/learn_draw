"""Connected components of the shaft's visible pixels.

If a single through-member is read as one thing, its visible pixels form one
fragment (or fragments that share an edge). If opaque plates cut it into pieces
that do not touch, it is drawn as several separate objects -- which is what the
readers reported. Reports each fragment's bbox and its vertical centre, because
an axonometric view also shifts the centres.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _repo; _repo.add_to_path()
import assemble

yaml_path, png_path = Path(sys.argv[1]), Path(sys.argv[2])
spec = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
fill = spec["parts"]["pin"]["boxes"]["shaft"]["fill"]
rgb = tuple(int(fill[i:i + 2], 16) for i in (1, 3, 5))
tones = {tuple(round(c * t) for c in rgb) for _, t in assemble.FACES}
bgfill = spec["background"]
bg = tuple(int(bgfill[i:i + 2], 16) for i in (1, 3, 5))

im = np.asarray(Image.open(png_path).convert("RGB")).astype(np.uint8)
h, w, _ = im.shape
flat = im.reshape(-1, 3)
keep = np.zeros(len(flat), bool)
for c in tones:
    keep |= (flat == np.array(c, np.uint8)).all(axis=1)
m = keep.reshape(h, w)

# Iterative flood fill over 4-neighbours (the scenes are small).
seen = np.zeros_like(m, bool)
frags = []
for y in range(h):
    for x in range(w):
        if not m[y, x] or seen[y, x]:
            continue
        stack, px = [(y, x)], []
        seen[y, x] = True
        while stack:
            cy, cx = stack.pop()
            px.append((cy, cx))
            for ny, nx in ((cy-1, cx), (cy+1, cx), (cy, cx-1), (cy, cx+1)):
                if 0 <= ny < h and 0 <= nx < w and m[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
        py = [p[0] for p in px]
        px_ = [p[1] for p in px]
        frags.append((len(px), min(px_), max(px_), min(py), max(py)))

frags = [f for f in frags if f[0] >= 40]
frags.sort(key=lambda f: f[1])
print(f"{len(frags)} shaft fragment(s) of >=40 px:")
for n, x0, x1, y0, y1 in frags:
    print(f"  x[{x0:3d},{x1:3d}] y[{y0:3d},{y1:3d}]  {n:5d} px  "
          f"vertical centre y={(y0 + y1) / 2:.0f}")
if len(frags) > 1:
    gaps = [(frags[i + 1][1] - frags[i][2] - 1) for i in range(len(frags) - 1)]
    centres = [(f[3] + f[4]) / 2 for f in frags]
    print(f"\nhorizontal gaps between fragments: {gaps} px")
    print(f"vertical centre spread: {max(centres) - min(centres):.0f} px")
    print("\n=> the one shaft is drawn as several objects that do not touch.")
