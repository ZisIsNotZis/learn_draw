"""Check candidate 3's retention claim from the study source, not from the picture.

Candidate 3 differs from candidate 1 by one deliberate change: the shaft protrudes
past each flange, so "flange contains the shaft end" is no longer the property that
holds -- the flange must instead be PIERCED by the shaft and bear on the plate's
outer face. Retention does not depend on the protrusion; it depends on the flange
being larger than the bore and pressed against the plate.

Exits 1 with a message if any assertion fails.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _repo; _repo.add_to_path()
import yaml

EPS = 1e-9
spec = yaml.safe_load((Path(__file__).resolve().parent.parent / "art" / "retained3.yaml")
                      .read_text(encoding="utf-8"))


def box(part, name):
    b = spec["parts"][part]["boxes"][name]
    assert spec["parts"][part].get("tip", 0) == 0 and spec["parts"][part].get("turn", 0) == 0
    at, size = b["at"], b["size"]
    origin = spec["parts"][part].get("at", [0, 0, 0])
    lo = [origin[i] + at[i] for i in range(3)]
    return lo, [lo[i] + size[i] for i in range(3)]


fails = []


def check(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


shaft = box("pin", "shaft")
fl, fr = box("pin", "flange_left"), box("pin", "flange_right")
pl, pr = box("fork", "plate_left"), box("fork", "plate_right")

check(shaft[0][0] < pl[0][0] and shaft[1][0] > pr[1][0],
      f"shaft spans x[{shaft[0][0]:g},{shaft[1][0]:g}], piercing both plates")
check(abs(fl[1][0] - pl[0][0]) < EPS,
      f"left flange inner face x={fl[1][0]:g} abuts plate_left outer face x={pl[0][0]:g}")
check(abs(fr[0][0] - pr[1][0]) < EPS,
      f"right flange inner face x={fr[0][0]:g} abuts plate_right outer face x={pr[1][0]:g}")

sw, sh = shaft[1][1] - shaft[0][1], shaft[1][2] - shaft[0][2]
for label, f, p in (("left", fl, pl), ("right", fr, pr)):
    fw, fh = f[1][1] - f[0][1], f[1][2] - f[0][2]
    check(fw > sw and fh > sh, f"{label} flange {fw:g}x{fh:g} exceeds bore {sw:g}x{sh:g} "
                               f"-> cannot pass the hole")
    check(shaft[0][0] < f[0][0] and shaft[1][0] > f[1][0],
          f"shaft x[{shaft[0][0]:g},{shaft[1][0]:g}] passes through {label} flange "
          f"x[{f[0][0]:g},{f[1][0]:g}] and protrudes past it")
    over = max(p[0][1] - f[0][1], f[1][1] - p[1][1])
    check(over > 0, f"{label} flange overhangs its plate in y by {over:g}")

others = sorted(b for part in spec["parts"] for b in spec["parts"][part]["boxes"]
                if (part, b) not in {("pin", "shaft"), ("pin", "flange_left"),
                                     ("pin", "flange_right")})
print("other boxes: " + ", ".join(others))

print()
if fails:
    print(f"{len(fails)} assertion(s) failed")
    sys.exit(1)
print("all geometry assertions hold")
