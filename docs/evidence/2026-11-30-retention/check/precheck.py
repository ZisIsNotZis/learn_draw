"""Pre-read checks for candidate 3 (PREREGISTRATION-3 section 3).

Criterion 2 is NOT "flange touches the shaft body" -- the plate legitimately hides
the shaft between plate and flange. The criterion is that the shaft is still visible
OUTBOARD of the flange, with no background between that end and the flange, so the
eye gets a continuous shaft -> flange -> plate order on one axis and nothing is
stranded.

Measured on the rendered 1:1 PNG by exact flat-colour match. Two details matter:
  * one part shows as several runs, because its faces are separate tones split by an
    antialiased edge -- merge runs separated by <= 2 px;
  * the two plates are different teal fills, so both must be masked.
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
boxes = {f"{p}.{b}": spec["parts"][p]["boxes"][b]
         for p in spec["parts"] for b in spec["parts"][p]["boxes"]}


def tones(fill):
    rgb = tuple(int(fill[i:i + 2], 16) for i in (1, 3, 5))
    return {tuple(round(c * t) for c in rgb) for _, t in assemble.FACES}


BG = tones(spec["background"]) | {tuple(int(spec["background"][i:i + 2], 16) for i in (1, 3, 5))}
im = np.asarray(Image.open(png_path).convert("RGB")).astype(np.uint8)
h, w, _ = im.shape
flat = im.reshape(-1, 3)


def mask(fills):
    colors = set().union(*(tones(f) for f in fills)) - BG
    keep = np.zeros(len(flat), bool)
    for c in colors:
        keep |= (flat == np.array(c, np.uint8)).all(axis=1)
    return keep.reshape(h, w)


sm = mask([boxes["pin.shaft"]["fill"]])
bm = mask([boxes["pin.flange_left"]["fill"], boxes["pin.flange_right"]["fill"]])
tm = mask([boxes["fork.plate_left"]["fill"], boxes["fork.plate_right"]["fill"]])
row = int(np.argmax(sm.sum(axis=1)))


def runs(m, merge=2):
    out, start = [], None
    for x in range(w):
        if m[x] and start is None:
            start = x
        elif not m[x] and start is not None:
            out.append([start, x - 1]); start = None
    if start is not None:
        out.append([start, w - 1])
    merged = []
    for r in out:
        if merged and r[0] - merged[-1][1] - 1 <= merge:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    return [(a, b) for a, b in merged if b - a >= 2]


s, b, t = runs(sm[row]), runs(bm[row]), runs(tm[row])
body = max(s, key=lambda r: r[1] - r[0])
print(f"frame {w}x{h}, shaft row y={row}")
print(f"  steel runs: {s}")
print(f"  brass runs: {b}")
print(f"  teal  runs: {t}")
print(f"  shaft body (between plates): x[{body[0]},{body[1]}]")

fails = []


def check(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


# Criterion 4 (added after the blind reads): the shaft must read as ONE member.
# The first version of this script omitted it, passed, and the drawing still failed --
# a criterion can be right while the instrument checking it is incomplete.
seen = np.zeros_like(sm, bool)
frags = []
for y in range(h):
    for x in range(w):
        if not sm[y, x] or seen[y, x]:
            continue
        stack, count = [(y, x)], 0
        seen[y, x] = True
        lo_x = hi_x = x
        while stack:
            cy, cx = stack.pop()
            count += 1
            lo_x, hi_x = min(lo_x, cx), max(hi_x, cx)
            for ny, nx in ((cy-1, cx), (cy+1, cx), (cy, cx-1), (cy, cx+1)):
                if 0 <= ny < h and 0 <= nx < w and sm[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
        if count >= 40:
            frags.append((lo_x, hi_x, count))
frags.sort()
check(len(frags) == 1,
      f"shaft reads as ONE member: {len(frags)} disconnected fragment(s) "
      f"{[(a, b) for a, b, _ in frags]} -- a through-member cut into pieces "
      f"cannot be judged for axial retention")

for label, out_sel in (("left", lambda r: r[1] < body[0]), ("right", lambda r: r[0] > body[1])):
    cand = [r for r in b if out_sel(r)]
    if not cand:
        check(False, f"{label}: no flange outboard of the shaft body"); continue
    fl = max(cand, key=lambda r: r[1] - r[0])
    outer = [r for r in s if (r[1] < fl[0] if label == "left" else r[0] > fl[1])]
    check(bool(outer), f"{label}: shaft visible outboard of flange x[{fl[0]},{fl[1]}] -> {outer}")
    if outer:
        edge = max(r[1] for r in outer) if label == "left" else min(r[0] for r in outer)
        gap = fl[0] - edge - 1 if label == "left" else edge - fl[1] - 1
        check(gap <= 2, f"{label}: shaft end meets flange, {gap} px background between")
    near = [r for r in t if not (r[1] < fl[0] - 6 or r[0] > fl[1] + 6)]
    check(bool(near), f"{label}: flange x[{fl[0]},{fl[1]}] meets plate runs {near}")

print()
sys.exit(1 if fails else 0)
