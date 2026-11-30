"""#4482 delivery + gates, run inside an export of the published commit.

Produce art/keeper2.{svg,png} from art/keeper2.yaml with the COMMITTED toolchain, then:
  gate 1  check/one_body.py       on the candidate PNG
  gate 3  check/visible_face.py   on the candidate YAML
  N1      the same check on a variant whose legs are pulled back into the shaft (z overlap)
          -- must be red, and red on the two `lies outside the shaft` assertions.
Exit 0 only if the candidate is green on both gates AND N1 is red as specified.

usage: run_gates.py <export-root> <out-dir-for-art>
"""
import copy
import subprocess
import sys
from pathlib import Path

import yaml

root = Path(sys.argv[1]).resolve()
art = Path(sys.argv[2]).resolve()
pkg = root / ".scratch/4444-keeper"
py = sys.executable
fails = []


def sh(*argv):
    return subprocess.run(list(argv), capture_output=True, text=True, cwd=root)


def build(spec, tag, work):
    yml = work / f"{tag}.yaml"
    svg = work / f"{tag}.svg"
    png = work / f"{tag}.png"
    # sort_keys=False on purpose: reordering `parts` changes which of two touching boxes
    # the depth solver emits first, and therefore changes pixels (measured: 882 px on the
    # delivered study). A gate receipt must describe the bytes we ship.
    yml.write_text(yaml.safe_dump(spec, sort_keys=False), encoding="utf-8")
    a = sh(py, "scripts/draw.py", "assemble", str(yml), "-o", str(svg))
    if a.returncode:
        print(f"ASSEMBLE FAILED {tag}:\n{a.stdout}\n{a.stderr}")
        raise SystemExit(1)
    r = sh(py, "scripts/draw.py", "render", str(svg), "-o", str(png), "--size", "720x400")
    if r.returncode:
        print(f"RENDER FAILED {tag}:\n{r.stdout}\n{r.stderr}")
        raise SystemExit(1)
    return yml, svg, png


def gates(spec, tag, work, want_green):
    yml, svg, png = build(spec, tag, work)
    g1 = sh(py, str(pkg / "check/one_body.py"), str(png), "--bg", "#e9edef")
    g3 = sh(py, str(pkg / "check/visible_face.py"), str(yml))
    print(f"--- {tag}: gate1 exit={g1.returncode} gate3 exit={g3.returncode} (want {'green' if want_green else 'RED'}) ---")
    print("gate1 last:", (g1.stdout.strip().splitlines() or [""])[-1])
    for line in g3.stdout.strip().splitlines():
        if line.startswith("FAIL") or "failure(s)" in line or line.startswith("PASS"):
            print("  gate3:", line.strip())
    if want_green:
        if g1.returncode or g3.returncode:
            fails.append(f"{tag} should be green but gate1={g1.returncode} gate3={g3.returncode}")
    else:
        if g3.returncode == 0:
            fails.append("N1 did not go red on gate 3 (FAIL-INSTRUMENT)")
        named = [l for l in g3.stdout.splitlines() if l.startswith("FAIL") and "lies outside the shaft" in l]
        if len(named) != 2:
            fails.append(f"N1 red on {len(named)} `lies outside the shaft` assertions, expected 2")
        if "2 failure(s)" not in g3.stdout:
            fails.append("N1 did not report exactly 2 failure(s)")
    return yml, svg, png


base = yaml.safe_load((art / "keeper2.yaml").read_text(encoding="utf-8"))

neg = copy.deepcopy(base)
neg["parts"]["cotter"]["boxes"]["leg_up"]["at"] = [-40, 6.5, -3.0]
neg["parts"]["cotter"]["boxes"]["leg_dn"]["at"] = [-40, 6.5, -3.0]

work = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else art
work.mkdir(parents=True, exist_ok=True)

yml, svg, png = gates(base, "candidate C1", work, True)
(art / "keeper2.svg").write_bytes(svg.read_bytes())
(art / "keeper2.png").write_bytes(png.read_bytes())
print(f"shipped SVG sha256 {subprocess.run(['sha256sum', str(art / 'keeper2.svg')], capture_output=True, text=True).stdout.split()[0]}")
print(f"shipped PNG sha256 {subprocess.run(['sha256sum', str(art / 'keeper2.png')], capture_output=True, text=True).stdout.split()[0]}")

gates(neg, "negative control N1", work, False)

print()
print(f"{len(fails)} problem(s)")
for f in fails:
    print(" ", f)
raise SystemExit(1 if fails else 0)
