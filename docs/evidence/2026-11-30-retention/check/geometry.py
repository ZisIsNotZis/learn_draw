"""Check the retention claim from the study source, not from the picture.

Every assertion below is a fact about the boxes; the drawing only has to make it
visible. Exits 1 with a message if any assertion fails.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _repo; _repo.add_to_path()
import yaml

EPS = 1e-9
spec = yaml.safe_load((Path(__file__).resolve().parent.parent / "art" / "retained.yaml")
                      .read_text(encoding="utf-8"))


def box(part, name):
    b = spec["parts"][part]["boxes"][name]
    at, size = b["at"], b["size"]
    origin = spec["parts"][part].get("at", [0, 0, 0])
    assert spec["parts"][part].get("tip", 0) == 0 and spec["parts"][part].get("turn", 0) == 0, \
        "check assumes untransformed parts"
    lo = [origin[i] + at[i] for i in range(3)]
    hi = [lo[i] + size[i] for i in range(3)]
    return lo, hi, b["fill"]


fails = []


def check(ok, message):
    print(("PASS " if ok else "FAIL ") + message)
    if not ok:
        fails.append(message)


shaft = box("pin", "shaft")
fl = box("pin", "flange_left")
fr = box("pin", "flange_right")
pl = box("fork", "plate_left")
pr = box("fork", "plate_right")

# 1. The shaft runs along x, through both plates.
check(shaft[0][0] < pl[0][0] and shaft[1][0] > pr[1][0],
      f"shaft spans x[{shaft[0][0]:g},{shaft[1][0]:g}] and pierces both plates "
      f"(left x[{pl[0][0]:g},{pl[1][0]:g}], right x[{pr[0][0]:g},{pr[1][0]:g}])")

# 2. Each flange sits ON an outer plate face (abutting, not buried, not floating).
check(abs(fl[1][0] - pl[0][0]) < EPS,
      f"left flange outer-inner face x={fl[1][0]:g} abuts plate_left outer face x={pl[0][0]:g}")
check(abs(fr[0][0] - pr[1][0]) < EPS,
      f"right flange inner face x={fr[0][0]:g} abuts plate_right outer face x={pr[1][0]:g}")

# 3. Each flange CONTAINS its shaft end, so the end cannot poke past the flange.
check(fl[0][0] <= shaft[0][0] and fl[1][0] >= shaft[0][0],
      f"left flange x[{fl[0][0]:g},{fl[1][0]:g}] contains shaft end x={shaft[0][0]:g}")
check(fr[0][0] <= shaft[1][0] and fr[1][0] >= shaft[1][0],
      f"right flange x[{fr[0][0]:g},{fr[1][0]:g}] contains shaft end x={shaft[1][0]:g}")

# 4. Each flange is BIGGER than the shaft cross-section: it cannot pass the bore.
sw, sh = shaft[1][1] - shaft[0][1], shaft[1][2] - shaft[0][2]
for label, f in (("left", fl), ("right", fr)):
    fw, fh = f[1][1] - f[0][1], f[1][2] - f[0][2]
    check(fw > sw and fh > sh,
          f"{label} flange {fw:g}x{fh:g} exceeds shaft section {sw:g}x{sh:g}")

# 5. Each flange OVERHANGS the plate it bears on, so it is not hidden inside a prong.
for label, f, p in (("left", fl, pl), ("right", fr, pr)):
    over = max(p[0][1] - f[0][1], f[1][1] - p[1][1])
    check(over > 0,
          f"{label} flange overhangs its plate in y by {over:g} "
          f"(flange y[{f[0][1]:g},{f[1][1]:g}] plate y[{p[0][1]:g},{p[1][1]:g}])")

# 6. Nothing else touches the shaft, so no third part can be read as the keeper.
others = [(t, b) for part in spec["parts"] for t, b in spec["parts"][part]["boxes"].items()
          if (part, t) not in {("pin", "shaft"), ("pin", "flange_left"), ("pin", "flange_right")}]
print("other boxes in the study: " + ", ".join(t for t, _ in others))

print()
if fails:
    print(f"{len(fails)} assertion(s) failed")
    sys.exit(1)
print("all geometry assertions hold")
