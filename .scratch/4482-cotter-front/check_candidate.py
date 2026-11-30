"""Gate + negative-control check for the #4482 candidate (#4482, throwaway).

Candidate C1 (admissible): legs moved toward the viewer to y=6.5, blade given a near
face out to y=11.0, z separation from the shaft unchanged.

Runs:
  * the two shipped gates on the candidate  (both should pass)
  * a negative control on a geometry that should NOT read as one keeper:
    the same change but with the legs' z separation removed (legs pulled to z=0,
    i.e. straight through the shaft). This must go red, proving the gates are not
    simply always green for any geometry.

usage: check_candidate.py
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


def candidate(base):
    spec = copy.deepcopy(base)
    b = spec["parts"]["cotter"]["boxes"]
    b["leg_up"]["at"] = [-40, 6.5, 9.5]
    b["leg_dn"]["at"] = [-40, 6.5, -16.5]
    b["blade"]["at"] = [-38, -2.5, -19.5]
    b["blade"]["size"] = [4, 13.5, 39]
    return spec


def negative(base):
    """Same shape, but the legs intersect the shaft (z overlap). Must fail gate 3."""
    spec = candidate(base)
    b = spec["parts"]["cotter"]["boxes"]
    b["leg_up"]["at"] = [-40, 6.5, -3.0]
    b["leg_dn"]["at"] = [-40, 6.5, -3.0]
    return spec


def run_gates(spec, tag, work, expect):
    yml, svg, png = work / f"{tag}.yaml", work / f"{tag}.svg", work / f"{tag}.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=True), encoding="utf-8")
    subprocess.run([PY, "scripts/draw.py", "assemble", str(yml), "-o", str(svg)],
                   cwd=REPO, check=True, capture_output=True)
    subprocess.run([PY, "scripts/draw.py", "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=REPO, check=True, capture_output=True)
    r1 = subprocess.run([PY, str(PKG / "check/one_body.py"), str(png), "--bg", "#e9edef"],
                        capture_output=True, text=True)
    r3 = subprocess.run([PY, str(PKG / "check/visible_face.py"), str(yml)],
                        capture_output=True, text=True)
    print(f"--- {tag} (expect {expect}) ---")
    print("gate1:", r1.stdout.strip().splitlines()[-1], f"exit={r1.returncode}")
    for line in r3.stdout.strip().splitlines():
        if line.startswith("FAIL") or "failure(s)" in line:
            print("gate3:", line.strip())
    print(f"gate3 exit={r3.returncode}")
    return r1.returncode, r3.returncode


def main():
    base = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    work = Path(tempfile.mkdtemp(prefix="4482-cand."))
    run_gates(candidate(base), "candidate C1", work, "both green")
    run_gates(negative(base), "negative control", work, "gate 3 red")


if __name__ == "__main__":
    main()
