"""r9 trial: build ONE variant of the grip/pose, measure it, crop both hands at 8x.

    python look/r9try.py NAME tip_bands wide_cm heel_cm [creases] [sag] [side_px] [a_u] [b_u]

Copies the slice's sources into look/r9work/NAME/, patches the numbers, builds, and writes
look/r9work/NAME/{out/artwork.png, handA8x.png, handB8x.png}.

`creases=1` injects the experiment this round exists to test: the load's DRAWN lower edge redrawn
as a narrow dark band ACROSS the hand, at a depth nearer than the hand. The argument for it is
physical and measured: when a hand closes on an edge, that edge's line does not stop at the hand —
it continues over the fingers as a crease. In r8 every hand is drawn nearer than the load's ink, so
the one line that could prove the hand crosses the edge is hidden *by the hand*. Three blind
readers of r7 and r8 all used the same words for the result ("no part of the object appears between
any two digits"; "the silhouette terminates at the cream and stops"). This tests whether restoring
the line fixes the read, without moving a single joint.

Never touches the slice's own files.
"""
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/mnt/d/vibe/learn_draw")
HERE = ROOT / ".scratch/3369-haul"

name = sys.argv[1]
tip_bands = float(sys.argv[2])
wide_cm = float(sys.argv[3])
heel_cm = float(sys.argv[4])
creases = len(sys.argv) > 5 and sys.argv[5] == "1"
sag = float(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[6] != "-" else None
side_px = float(sys.argv[7]) if len(sys.argv) > 7 and sys.argv[7] != "-" else None
a_u = float(sys.argv[8]) if len(sys.argv) > 8 else None
b_u = float(sys.argv[9]) if len(sys.argv) > 9 else None

CREASE_CODE = '''
    # ---- r9 EXPERIMENT: the edge is still an edge where the hand covers it ----
    # Same drawn contour the face is built from (W.contour), so this line cannot drift off the
    # edge it is about. Two points per station: the crease is a band, not a 1 px stroke — at
    # 2.6 px/cm a stroke is a hairline and three readers have already called hairlines damage.
    _cw = wide * 1.00 / LEN
    _ua, _ub = max(0.0, u - _cw), min(1.0, u + _cw)
    _steps = 7
    _up, _dn = [], []
    for _k in range(_steps + 1):
        _uu = _ua + (_ub - _ua) * _k / _steps
        # pull the band 1.15 cm up the face and push it 0.55 cm past the edge, in the same
        # contour-relative units the hand is drawn in.
        _p0 = ACROSS(_uu, 0.0, -0.95)
        _p1 = ACROSS(_uu, 0.0, 0.40)
        _up.append(_p0)
        _dn.append(_p1)
    _poly(cel, f"{tag}-edge-crease", _up + _dn[::-1], base + 0.50, shade(P.MATTRESS_EDGE, 0.34), ink=None)
'''

work = HERE / "look/r9work" / name
if work.exists():
    shutil.rmtree(work)
work.mkdir(parents=True)
shutil.copy2(HERE / "build-haul.py", work / "build-haul.py")
for d in ("haul", "vendor"):
    shutil.copytree(HERE / d, work / d, ignore=shutil.ignore_patterns("__pycache__"))

grip = work / "haul/parts_grip.py"
src = grip.read_text()


def sub(text, pattern, repl, what):
    assert re.search(pattern, text, flags=re.M), f"{what} not found"
    return re.sub(pattern, repl, text, flags=re.M)


src = sub(src, r"^TIP_BANDS = [0-9.]+", f"TIP_BANDS = {tip_bands}", "TIP_BANDS")
src = sub(src, r"^HEEL_CM = -[0-9.]+", f"HEEL_CM = {heel_cm}", "HEEL_CM")
src = sub(src, r"^\s+wide = [0-9.]+", f"    wide = {wide_cm}", "wide")
if creases:
    anchor = "    # 2. the knuckle band"
    assert anchor in src
    src = src.replace(anchor, CREASE_CODE + "\n" + anchor, 1)
grip.write_text(src)

world = work / "haul/world.py"
w = world.read_text()
if sag is not None:
    w = sub(w, r"^SAG = [0-9.]+", f"SAG = {sag}", "SAG")
if side_px is not None:
    w = sub(w, r"^SIDE_PX = [0-9.]+", f"SIDE_PX = {side_px}", "SIDE_PX")
if a_u is not None and b_u is not None:
    w = sub(w, r'^GRIP_U = \{"a": [0-9.]+, "b": [0-9.]+\}',
            f'GRIP_U = {{"a": {a_u}, "b": {b_u}}}', "GRIP_U")
world.write_text(w)

out = work / "out"
r = subprocess.run([sys.executable, "build-haul.py", "--out", str(out)], cwd=str(work),
                   capture_output=True, text=True)
print("build exit", r.returncode)
if r.returncode:
    print(r.stdout[-1200:], r.stderr[-2500:])
    raise SystemExit(1)

sys.path.insert(0, str(work))
sys.path.insert(0, str(work / "vendor"))
for m in [m for m in sys.modules if m == "haul" or m.startswith("haul.")]:
    del sys.modules[m]
from haul import world as W  # noqa: E402

a = np.asarray(Image.open(out / "artwork.png").convert("RGB")).astype(int)
H, Wd = a.shape[:2]
SKIN = [(154, 108, 82), (160, 117, 92), (132, 93, 71), (108, 76, 57), (111, 78, 59), (140, 100, 76)]
skin = np.zeros((H, Wd), bool)
for c in SKIN:
    skin |= (np.abs(a - np.array(c)).max(axis=2) <= 6)

ST = [(i / 300.0, W.slab_spine(i / 300.0)) for i in range(301)]
band = W.SIDE_PX / W.SCALE
# the drawn lower contour, in paper pixels, for the "edge under the hand" test
CONTOUR = [W.paper(*W.contour(i / 300.0, +1)) for i in range(301)]


def across_cm(px, py):
    pcm = ((px - W.ORIGIN[0]) / W.SCALE, (W.ORIGIN[1] - py) / W.SCALE)
    d, u, c = min(((math.dist(c, pcm), u, c) for u, c in ST), key=lambda t: t[0])
    n = W.contour(u, +1)
    wx, wy = n[0] - c[0], n[1] - c[1]
    ln = math.hypot(wx, wy) or 1.0
    v = (pcm[0] - c[0], pcm[1] - c[1])
    s = (v[0] * wx + v[1] * wy) / ln
    return s - W.half_width(u)


ys, xs = np.nonzero(skin)
print(f"band {band:.2f} cm; tips {tip_bands} bands = {band*tip_bands:.2f} cm; "
      f"wide {wide_cm} cm; heel {heel_cm} cm; crease={creases}; sag={sag}; side_px={side_px}")
for tag, x0, x1, y0 in (("A", 0, 300, 200), ("B", 300, Wd, 330)):
    sel = (xs >= x0) & (xs < x1) & (ys > y0)
    past = np.array([across_cm(x, y) for y, x in zip(ys[sel], xs[sel])])
    if not len(past):
        print(f"{tag}: no skin")
        continue
    face = int((past < 0).sum())
    onb = int(((past >= 0) & (past <= band)).sum())
    air = int((past > band).sum())
    bx = xs[sel]
    print(f"{tag}: n={len(past)} past-edge {past.min():+.2f}..{past.max():+.2f} cm | "
          f"face {face} band {onb} AIR {air} ({100*air/len(past):.0f}% floating) | "
          f"x {bx.min()}..{bx.max()}")

# does the drawn edge line survive INSIDE each hand's x-span? This is the measured form of the
# readers' test: a hand that is in front of the edge hides the edge's own line.
for tag, x0, x1, y0 in (("A", 0, 300, 200), ("B", 300, Wd, 330)):
    sel = (xs >= x0) & (xs < x1) & (ys > y0)
    if not sel.any():
        continue
    hy = ys[sel].mean()
    near = [(x, y) for (x, y) in CONTOUR if xs[sel].min() - 2 <= x <= xs[sel].max() + 2]
    dark = 0
    for (cx, cy) in near:
        px = int(round(cx))
        py = int(round(cy))
        if 0 <= px < Wd and 0 <= py < H and a[py, px].max() < 120:
            dark += 1
    print(f"{tag}: contour stations under the hand {len(near)}, of which drawn dark {dark}")

im = Image.open(out / "artwork.png").convert("RGB")
for tag, box in (("handA", (70, 215, 200, 320)), ("handB", (340, 320, 480, 410))):
    im.crop(box).resize(((box[2] - box[0]) * 8, (box[3] - box[1]) * 8), Image.NEAREST) \
      .save(work / f"{tag}8x.png")
im.save(work / "full.png")
print("wrote", out / "artwork.png")
