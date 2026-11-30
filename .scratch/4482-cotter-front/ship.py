"""#4482 ship: assemble art/keeper2.yaml AS WRITTEN (no re-serialization) and render it.

Re-serializing with sort_keys=True changes the order of `parts`, which changes the order the
depth solver sees touching boxes in, which changes pixels (measured: 698 px, max 58). The
delivered artifact must come from the file as a person would run it.

usage: ship.py <export-root> <art-dir>
"""
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
art = Path(sys.argv[2]).resolve()
py = sys.executable
yaml_path = art / "keeper2.yaml"
svg_path = art / "keeper2.svg"
png_path = art / "keeper2.png"


def sh(*argv):
    return subprocess.run(list(argv), capture_output=True, text=True, cwd=root)


a = sh(py, "scripts/draw.py", "assemble", str(yaml_path), "-o", str(svg_path))
print("assemble exit", a.returncode, a.stdout.strip())
if a.returncode:
    print(a.stderr)
    raise SystemExit(1)

hashes = []
for i in range(2):
    out = png_path if i == 0 else Path(f"/tmp/4482-repeat-{i}.png")
    r = sh(py, "scripts/draw.py", "render", str(svg_path), "-o", str(out), "--size", "720x400")
    if r.returncode:
        print("render failed", r.stdout, r.stderr)
        raise SystemExit(1)
    h = subprocess.run(["sha256sum", str(out)], capture_output=True, text=True).stdout.split()[0]
    hashes.append(h)
    print(f"render #{i + 1} {out} {h}")

same = len(set(hashes)) == 1
print("render determinism:", "SAME" if same else "DIFFERENT")
for p in (svg_path, png_path):
    print(p.name, subprocess.run(["sha256sum", str(p)], capture_output=True, text=True).stdout.split()[0])
raise SystemExit(0 if same else 1)
