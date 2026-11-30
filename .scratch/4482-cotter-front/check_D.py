"""Gate check for candidate D (#4482, throwaway; writes only to a temp dir).

Candidate D: the cotter's blade is given depth toward the viewer (its y extent grows
from 5 to 16.5), so its near face stands in FRONT of the pin shaft instead of being
cut in half by it. Legs keep their positions.

This runs the two shipped gates on that variant and prints whether they survive:
  gate 1  one_body.py      -- exactly one connected body in the pixels
  gate 3  visible_face.py  -- geometric assertions about the retaining face

usage: check_D.py
"""
import copy
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
PKG = REPO / ".scratch/4444-keeper"
SRC = PKG / "art/keeper.yaml"
PY = sys.executable


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    spec = copy.deepcopy(base)
    blade = spec["parts"]["cotter"]["boxes"]["blade"]
    blade["at"] = [-38, -2.5, -19.5]
    blade["size"] = [4, 16.5, 39]

    work = Path(tempfile.mkdtemp(prefix="4482-D."))
    yml, svg, png = work / "D.yaml", work / "D.svg", work / "D.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=True), encoding="utf-8")
    subprocess.run([PY, "scripts/draw.py", "assemble", str(yml), "-o", str(svg)],
                   cwd=REPO, check=True, capture_output=True)
    subprocess.run([PY, "scripts/draw.py", "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=REPO, check=True, capture_output=True)

    print("=== gate 1 (one_body) on D ===")
    r1 = subprocess.run([PY, str(PKG / "check/one_body.py"), str(png), "--bg", "#e9edef"],
                        capture_output=True, text=True)
    print(r1.stdout.strip())
    print(f"gate1 exit={r1.returncode}")

    print("=== gate 3 (visible_face) on D's YAML ===")
    r3 = subprocess.run([PY, str(PKG / "check/visible_face.py"), str(yml)],
                        capture_output=True, text=True)
    print(r3.stdout.strip()[-1800:])
    print(f"gate3 exit={r3.returncode}")


if __name__ == "__main__":
    main()
