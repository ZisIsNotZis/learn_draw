"""Gate check for candidate Q (#4482, throwaway; writes only to a temp dir).

Candidate Q: re-seat the whole cotter on the pin's near side.
  * leg_up / leg_dn move to y=+9.5 (the viewer side), keeping their z span
  * blade grows a near face (y -2.5..14) so it is not split by the shaft

usage: check_Q.py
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


def build(base):
    spec = copy.deepcopy(base)
    boxes = spec["parts"]["cotter"]["boxes"]
    boxes["leg_up"]["at"] = [-40, 9.5, 2.5]
    boxes["leg_dn"]["at"] = [-40, 9.5, -9.5]
    boxes["blade"]["at"] = [-38, -2.5, -19.5]
    boxes["blade"]["size"] = [4, 16.5, 39]
    return spec


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    spec = build(base)
    work = Path(tempfile.mkdtemp(prefix="4482-Q."))
    yml, svg, png = work / "Q.yaml", work / "Q.svg", work / "Q.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=True), encoding="utf-8")
    subprocess.run([PY, "scripts/draw.py", "assemble", str(yml), "-o", str(svg)],
                   cwd=REPO, check=True, capture_output=True)
    subprocess.run([PY, "scripts/draw.py", "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=REPO, check=True, capture_output=True)

    r1 = subprocess.run([PY, str(PKG / "check/one_body.py"), str(png), "--bg", "#e9edef"],
                        capture_output=True, text=True)
    print("=== gate 1 ===")
    print(r1.stdout.strip())
    print(f"gate1 exit={r1.returncode}")

    r3 = subprocess.run([PY, str(PKG / "check/visible_face.py"), str(yml)],
                        capture_output=True, text=True)
    print("=== gate 3 ===")
    print(r3.stdout.strip())
    print(f"gate3 exit={r3.returncode}")
    print(f"paths: {png}")


if __name__ == "__main__":
    main()
