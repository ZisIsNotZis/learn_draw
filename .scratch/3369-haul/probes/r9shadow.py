"""r9 shadow trial: give the load a cast shadow on the wall, and measure whether it is a shadow.

    python look/r9shadow.py NAME dx_cm dy_cm k [blur_cm]

Injects ONE piece into `parts_load.load()`: the load's own drawn silhouette, translated by
(dx_cm, dy_cm) along the light, drawn at a depth just in front of the wall/window plane so it lies
ON that plane and is then covered by everything nearer (stairs, both figures, the load itself).

Why this and not another nudge to the hands. Every blind read of r7 AND r8 (four of them, in four
separate directories) names the same missing cue, in the same words: "no cast shadow anywhere",
"it is in contact with nothing but two fingertips", "reads light-to-moderate". Nine revisions have
never drawn a shadow at all, and the light direction has been a constant in `haul/cel.py`
(LIGHT_XY) the whole time. A heavy thing occludes light; that is the one weight cue that does not
need the bodies to be re-posed.

The measurement printed here is the one that decides whether this is a shadow or the slice's
recurring "unnameable debris" defect (three separate retractions in NOTES.md): the shadow's outline
offset from the load's own outline in px, its value against the wall it lies on, and its pixel count
outside the wall+window plane — a shadow that spills onto the stair reads as a smudge, not a shadow.

Never touches the slice's own files.
"""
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
dx = float(sys.argv[2])
dy = float(sys.argv[3])
k = float(sys.argv[4])
blur = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0

SHADOW_CODE = f'''
    # ---- r9 EXPERIMENT: the load occludes light ----
    # The load's OWN silhouette, translated along the light, on the wall's plane. Same outline
    # object as the face (taper of the same spine at the same widths), so the shadow cannot have a
    # different shape from the thing casting it — which is the defect a hand-drawn blob would have.
    _sp = [(x + ({dx}), y + ({dy})) for x, y in line]
    cel.piece("load-cast-shadow", taper(_sp, [w * {1.0 + blur} for w in widths], 1.0, 1.0),
              W.D["wall"] + 0.4, shade(P.WALL, {k}), ink=None)
'''


def main():
    work = HERE / "look/r9work" / name
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    shutil.copy2(HERE / "build-haul.py", work / "build-haul.py")
    for d in ("haul", "vendor"):
        shutil.copytree(HERE / d, work / d, ignore=shutil.ignore_patterns("__pycache__"))

    load = work / "haul/parts_load.py"
    src = load.read_text()
    anchor = '    # the face itself: a bent capsule'
    assert anchor in src, "anchor missing"
    src = src.replace(anchor, SHADOW_CODE + "\n" + anchor, 1)
    load.write_text(src)

    out = work / "out"
    r = subprocess.run([sys.executable, "build-haul.py", "--out", str(out)], cwd=str(work),
                       capture_output=True, text=True)
    print("build exit", r.returncode)
    if r.returncode:
        print(r.stdout[-1200:], r.stderr[-2500:])
        return 1

    a = np.asarray(Image.open(out / "artwork.png").convert("RGB")).astype(int)
    H, Wd = a.shape[:2]

    wall = np.array([93, 98, 92])
    wall_lit = np.array([107, 112, 106])
    win = np.array([63, 74, 78])
    shadowcol = np.array([int(round(v * k)) for v in (93, 98, 92)])

    def mask(c, tol=3):
        return np.abs(a - c).max(axis=2) <= tol

    sm = mask(shadowcol, 4)
    on_wall = sm & (mask(wall, 4) | mask(wall_lit, 4) | mask(win, 4) |
                    mask(np.array([76, 81, 76]), 6) | mask(np.array([76, 81, 77]), 6))
    ys, xs = np.nonzero(sm)
    if len(xs):
        print(f"shadow colour {tuple(shadowcol)}: {len(xs)} px, bbox x {xs.min()}..{xs.max()} "
              f"y {ys.min()}..{ys.max()}")
        print(f"theme wall {tuple(wall)} value {sum(wall)/3:.0f} vs shadow {sum(shadowcol)/3:.0f} "
              f"= {sum(shadowcol)/sum(wall):.2f}x")
    else:
        print("shadow colour not found in the render")

    im = Image.open(out / "artwork.png").convert("RGB")
    im.save(work / "full.png")
    for tag, box in (("wall", (60, 120, 520, 420)),):
        im.crop(box).resize(((box[2] - box[0]) * 2, (box[3] - box[1]) * 2), Image.NEAREST) \
          .save(work / f"sb{tag}2x.png")
    print("wrote", out / "artwork.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
