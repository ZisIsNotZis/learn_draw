"""r9 pose trial: build ONE variant of the carried stance and MEASURE it in degrees and pixels.

    python look/r9pose.py NAME KEY=VAL [KEY=VAL ...]

    KEY is a name in haul/world.py (e.g. B_HIP='(22.0, 153.0)'), or one of the aliases:
      B_FOOT=frontx,backx   B_KNEE=frontx,fronty   A_HIP=y   A_SHOULDER_FRONT=x,y

Copies the slice's sources into look/r9work/NAME/, applies the patches, builds into
look/r9work/NAME/out/, and prints the pose numbers a reader actually judges:

  trunk lean        degrees of the hip->neck line from vertical (positive = leaning toward +x)
  knee flexion      interior angle at the knee; 180 is a straight leg, ~150 is a VISIBLE bend at
                    2.6 px/cm. Measured, not eyeballed.
  stance width      paper px between the two boots
  reach margins     how close each arm is to its own maximum span; a value within 0.5 cm of the
                    limit means the next change will throw instead of draw.

`elbow()` raises when a span is unreachable, so a bad pose fails before a PNG exists.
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
patches = [a.split("=", 1) for a in sys.argv[2:]]

work = HERE / "look/r9work" / name
if work.exists():
    shutil.rmtree(work)
work.mkdir(parents=True)
shutil.copy2(HERE / "build-haul.py", work / "build-haul.py")
for d in ("haul", "vendor"):
    shutil.copytree(HERE / d, work / d, ignore=shutil.ignore_patterns("__pycache__"))

world = work / "haul/world.py"
w = world.read_text()

ALIAS = {"B_FOOT": ("B_FOOT_FRONT", "B_FOOT_BACK", "x"),
         "A_FOOT": ("A_FOOT_FRONT", "A_FOOT_BACK", "x"),
         "B_KNEE": ("B_KNEE_FRONT", None, "xy"),
         "A_KNEE": ("A_KNEE_FRONT", None, "xy"),
         "A_HIP": ("A_HIP", None, "y"),
         "A_SHOULDER_FRONT": ("A_SHOULDER_FRONT", None, "xy"),
         "B_SHOULDER_FRONT": ("B_SHOULDER_FRONT", None, "xy")}

for key, val in patches:
    if key not in ALIAS:
        pat = re.compile(rf"^{key} = .*$", re.M)
        assert pat.search(w), f"{key} not found in world.py"
        w = pat.sub(f"{key} = {val}", w)
        continue
    first, second, kind = ALIAS[key]
    vals = [float(v) for v in val.split(",")]
    if kind == "x":
        a = re.search(rf"^{first} = \(([-\d.]+), ([-\d.]+)\)", w, re.M)
        assert a, first
        w = w[:a.start()] + f"{first} = ({vals[0]}, {a.group(2)})" + w[a.end():]
        b = re.search(rf"^{second} = \(([-\d.]+), ([-\d.]+)\)", w, re.M)
        assert b, second
        w = w[:b.start()] + f"{second} = ({vals[1]}, {b.group(2)})" + w[b.end():]
    elif kind == "xy":
        a = re.search(rf"^{first} = \(([-\d.]+), ([-\d.]+)\)", w, re.M)
        assert a, first
        w = w[:a.start()] + f"{first} = ({vals[0]}, {vals[1]})" + w[a.end():]
    elif kind == "y":
        a = re.search(rf"^{first} = \(([-\d.]+), ([-\d.]+)\)", w, re.M)
        assert a, first
        w = w[:a.start()] + f"{first} = ({a.group(1)}, {vals[0]})" + w[a.end():]

world.write_text(w)

out = work / "out"
r = subprocess.run([sys.executable, "build-haul.py", "--out", str(out)], cwd=str(work),
                   capture_output=True, text=True)
print("build exit", r.returncode)
if r.returncode:
    print(r.stdout[-1500:], r.stderr[-2500:])
    raise SystemExit(1)

sys.path.insert(0, str(work))
sys.path.insert(0, str(work / "vendor"))
for m in [m for m in sys.modules if m == "haul" or m.startswith("haul.")]:
    del sys.modules[m]
from haul import world as W  # noqa: E402


def lean(hip, neck):
    dx = neck[0] - hip[0]
    dy = neck[1] - hip[1]
    return math.degrees(math.atan2(dx, dy))


def flex(hip, knee, foot):
    a, b, c = (np.array(p, float) for p in (hip, knee, foot))
    u, v = a - b, c - b
    cosang = float(u @ v) / (np.linalg.norm(u) * np.linalg.norm(v))
    return math.degrees(math.acos(max(-1.0, min(1.0, cosang))))


print(f"SAG {W.SAG}  GRIP_U {W.GRIP_U}")
for tag, hip, neck, kneef, footf in (("A", W.A_HIP, W.A_NECK, W.A_KNEE_FRONT, W.A_FOOT_FRONT),
                                     ("B", W.B_HIP, W.B_NECK, W.B_KNEE_FRONT, W.B_FOOT_FRONT)):
    print(f"{tag}: trunk lean {lean(hip, neck):+.1f} deg | front knee {flex(hip, kneef, footf):.1f} deg"
          f" | hip height {hip[1]:.1f}")

for tag, fa, fb in (("A", W.A_FOOT_BACK, W.A_FOOT_FRONT), ("B", W.B_FOOT_BACK, W.B_FOOT_FRONT)):
    print(f"{tag}: stance {abs(fa[0]-fb[0])*W.SCALE:.0f} px ({abs(fa[0]-fb[0]):.1f} cm)")

for tag, sh, hand, upper, fore in (
        ("A near", W.A_SHOULDER_FRONT, W.A_HAND_NEAR, 32.0, 28.0),
        ("B near", W.B_SHOULDER_FRONT, W.B_HAND_NEAR, 31.0, 27.0)):
    span = math.dist(sh, hand)
    print(f"{tag}: shoulder->hand {span:.2f} cm of {upper + fore:.1f} max "
          f"(margin {upper + fore - span:.2f} cm)")

for tag, hip, foot in (("A", W.A_HIP, W.A_FOOT_FRONT), ("B", W.B_HIP, W.B_FOOT_FRONT)):
    print(f"{tag}: near foot {foot[0] - hip[0]:+.1f} cm from hip "
          f"({abs(foot[0] - hip[0]) * W.SCALE:.0f} px)")

im = Image.open(out / "artwork.png").convert("RGB")
im.save(work / "full.png")
for tag, box in (("A", (20, 40, 200, 520)), ("B", (280, 250, 440, 660))):
    im.crop(box).resize(((box[2] - box[0]) * 2, (box[3] - box[1]) * 2), Image.NEAREST) \
      .save(work / f"pose{tag}2x.png")
print("wrote", out / "artwork.png")
