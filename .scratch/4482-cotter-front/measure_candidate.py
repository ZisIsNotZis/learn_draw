"""#4482 candidate runner. Imports the committed instrument (measure_prediction.report)
unchanged and applies PREREGISTRATION.md §4's single geometry change, then reads P1/P2/P3.

Also prints an independent z-separation verdict for every geometry it touches, because
check/visible_face.py:97 accepts a leg that passes straight through the shaft (see
PREREGISTRATION.md §8); the gate green is not evidence of geometric legality here.

usage: measure_candidate.py            (run inside an export of the published commit)
"""
import copy
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measure_prediction as mp  # noqa: E402

SRC = mp.PKG / "art/keeper.yaml"


def spans(spec):
    out = {}
    for part, body in spec["parts"].items():
        for label, box in body["boxes"].items():
            at, size = box.get("at", [0, 0, 0]), box["size"]
            out[f"{part}.{label}"] = [(at[i], at[i] + size[i]) for i in range(3)]
    return out


def overlap(a, b, axis):
    return min(a[axis][1], b[axis][1]) - max(a[axis][0], b[axis][0])


def admissible(spec, tag):
    """Every cotter box must be clear of the shaft in z, and must meet the blade in x."""
    s = spans(spec)
    shaft = s["pin.shaft"]
    ok = True
    for leg in ("cotter.leg_up", "cotter.leg_dn"):
        oz = overlap(s[leg], shaft, 2)
        ox = overlap(s[leg], s["cotter.blade"], 0)
        verdict = "clear" if oz <= 0 else "INTERSECTS SHAFT"
        ok &= oz <= 0 and ox > 0
        print(f"  z-check {tag:18s} {leg:14s} z-overlap with shaft {oz:+6.1f} ({verdict}), "
              f"x-overlap with blade {ox:+5.1f}")
    return ok


def candidate(base):
    spec = copy.deepcopy(base)
    b = spec["parts"]["cotter"]["boxes"]
    b["leg_up"]["at"] = [-40, 6.5, 9.5]
    b["leg_dn"]["at"] = [-40, 6.5, -16.5]
    b["blade"]["at"] = [-38, -2.5, -19.5]
    b["blade"]["size"] = [4, 13.5, 39]
    return spec


def negative(base):
    """N1: same shape, legs pulled into the shaft (z overlap). Must red gate 3."""
    spec = candidate(base)
    b = spec["parts"]["cotter"]["boxes"]
    b["leg_up"]["at"] = [-40, 6.5, -3.0]
    b["leg_dn"]["at"] = [-40, 6.5, -3.0]
    return spec


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    work = Path(sys.argv[1]) if len(sys.argv) > 1 else mp.Path("/tmp/4482-cand.")
    work.mkdir(parents=True, exist_ok=True)
    for tag, spec in (("baseline (delivered)", base),
                      ("candidate C1 (§4)", candidate(base)),
                      ("negative control N1", negative(base))):
        print(f"=== {tag} ===")
        admissible(spec, tag.split()[0])
        mp.report(work, spec, tag.replace(" ", "-").replace("(", "").replace(")", "").replace("§", "s"))
        print()


if __name__ == "__main__":
    main()
