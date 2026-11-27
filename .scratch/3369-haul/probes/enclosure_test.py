"""Does any hand enclose the edge it holds? Three tests; only the third decides it.

TEST 3 (both-sides test) is the one that answers the question, and it answers it the opposite way to
the first two. If the load is painted on BOTH sides of a hand in the same row, the hand is drawn
*inside the pale surface*: there is no edge between its digits, only face continuing past them. A
hand can only enclose an edge that exists at the hand. Measured on r9: **14 rows at A, 5 rows at B**.
That is the defect, stated as a measurement, and it agrees with readers p and r and contradicts the
naive reading of TEST 1.

---

Two earlier versions of this probe, kept because each was wrong in an instructive way.

TEST 1 (horizontal slit): in a row through a hand, is a run of pale face strictly between two runs

TEST 1 (horizontal slit): in a row through a hand, is a run of pale face strictly between two runs
of skin? This is the test most readers of r7/r8 used. It can only see a pinch that spans a row, so a
thumb above and fingers below, with pale between them in the *vertical* direction, returns 0. On r9
it returns 0 at both hands, and by inspection of the pixel map below that is a FALSE NEGATIVE.

TEST 2 (patch test): label the pale face globally into connected components. Then, for pale pixels
near a hand, report which component each belongs to and where that component extends. A patch cut
off from the load's main mass by the hand's own outline, with skin on more than one side of it, is
the load seen *through* the hand — the only pixel evidence that a hand straddles an edge.

A second version collected components *inside a window* and printed "detached from the load" for
anything not labelled main. That was wrong: a component whose bbox touches the window edge simply
continues outside the window. The bbox and the global component id are the things to read.

The lesson is the same one the readers kept teaching: a test can return 0 and still be measuring the
wrong geometry. TEST 1 asks whether pale sits *between* skin; nothing in the picture requires a grip
to look like that.

    .venv/bin/python .scratch/3369-haul/probes/enclosure_test.py [revision]
"""
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
rev = sys.argv[1] if len(sys.argv) > 1 else "r9"

FACE = {(217, 211, 195), (206, 200, 185), (189, 178, 148), (180, 174, 158),
        (184, 176, 144), (161, 154, 130), (158, 151, 130)}
SKIN = {(154, 108, 82), (160, 117, 92), (108, 76, 57), (111, 78, 59), (140, 96, 72),
        (132, 93, 71), (168, 124, 96), (128, 88, 66), (146, 102, 76), (120, 85, 67),
        (101, 75, 60)}


def mk(a, cols):
    o = np.zeros(a.shape[:2], bool)
    for c in cols:
        o |= (a[:, :, 0] == c[0]) & (a[:, :, 1] == c[1]) & (a[:, :, 2] == c[2])
    return o


def components(mask):
    H, W = mask.shape
    lab = np.full(mask.shape, -1, int)
    sizes, n = {}, 0
    for y in range(H):
        for x in range(W):
            if mask[y, x] and lab[y, x] < 0:
                q = deque([(y, x)])
                lab[y, x] = n
                cnt = 0
                while q:
                    cy, cx = q.popleft()
                    cnt += 1
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and lab[ny, nx] < 0:
                            lab[ny, nx] = n
                            q.append((ny, nx))
                sizes[n] = cnt
                n += 1
    return lab, sizes


def runs(row, lo, hi):
    out, s = [], None
    for x in range(lo, hi + 1):
        if row[x] and s is None:
            s = x
        elif not row[x] and s is not None:
            out.append((s, x - 1))
            s = None
    if s is not None:
        out.append((s, hi))
    return out


a = np.asarray(Image.open(HERE / f"evidence/{rev}/artwork.png").convert("RGB")).astype(int)
face, skin = mk(a, FACE), mk(a, SKIN)
lab, sizes = components(face)
main = max(sizes, key=sizes.get)
print(f"{rev}: {len(sizes)} pale components; the load's main mass is {sizes[main]} px "
      f"(component {main})")

for tag, (x0, x1, y0, y1) in (("A", (88, 152, 232, 296)), ("B", (378, 470, 342, 408))):
    xhi = min(x1, a.shape[1] - 1)
    hits = []
    for y in range(y0, y1 + 1):
        sk = runs(skin[y], x0, xhi)
        if len(sk) < 2:
            continue
        for i in range(len(sk) - 1):
            for fa, fb in runs(face[y], x0, xhi):
                if fa > sk[i][1] and fb < sk[i + 1][0]:
                    hits.append((y, sk[i], (fa, fb), sk[i + 1]))
    print(f"\n  TEST 1 {tag}: rows with pale strictly between two skin runs = {len(hits)}")

    both = []
    for y in range(y0, y1 + 1):
        skx = [x for x in range(x0, xhi) if skin[y, x]]
        if not skx:
            continue
        lo, hi = min(skx), max(skx)
        if any(face[y, x] for x in range(x0, lo)) and any(face[y, x] for x in range(hi + 1, xhi)):
            both.append((y, lo, hi))
    print(f"  TEST 3 {tag}: rows where skin has pale on BOTH sides = {len(both)}  "
          f"{'-> hand painted INSIDE the face; no edge between its digits' if both else ''}")

    per_comp = {}
    for y in range(y0, y1 + 1):
        for x in range(x0, xhi):
            l = lab[y, x]
            if l >= 0:
                per_comp.setdefault(l, []).append((y, x))
    for l, pts in sorted(per_comp.items(), key=lambda kv: -len(kv[1])):
        ys = np.array([p[0] for p in pts])
        xs = np.array([p[1] for p in pts])
        touch = sum(1 for y, x in pts for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))
                    if skin[y + dy, x + dx])
        kind = "LOAD (main mass)" if l == main else f"separate patch (component {l})"
        clipped = (" [window-clipped; see its own bbox below]" if
                   (xs.min() <= x0 or xs.max() >= xhi - 1 or ys.min() <= y0 or ys.max() >= y1) else "")
        print(f"  TEST 2 {tag}: {kind}: {len(pts)} px in window of {sizes[l]} total, "
              f"bbox x {xs.min()}..{xs.max()} y {ys.min()}..{ys.max()}, "
              f"{touch} window px adjacent to skin{clipped}")
