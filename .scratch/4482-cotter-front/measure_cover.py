"""#4482: per-part coverage of the legs' footprint, in the YAML's own key order.

PREREGISTRATION.md §1 says the blade is the biggest single occluder of the legs (2598 px under
the sorted-key instrument). Re-measure per part under file key order, because that changed the
blade number to 637. Same method as measure_prediction.py: render legs-alone, then legs-alone
plus one other part, and count footprint pixels that change by >= 8 per channel.

usage: measure_cover.py <workdir>
"""
import copy
import subprocess
import sys
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measure_prediction as mp  # noqa: E402

PY = sys.executable
BG = mp.BG
VIS = mp.VIS


def render(work, tag, spec):
    yml, svg, png = work / f"{tag}.yaml", work / f"{tag}.svg", work / f"{tag}.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=False), encoding="utf-8")
    subprocess.run([PY, str(mp.REPO / "scripts/draw.py"), "assemble", str(yml), "-o", str(svg)],
                   cwd=mp.REPO, check=True, capture_output=True)
    subprocess.run([PY, str(mp.REPO / "scripts/draw.py"), "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=mp.REPO, check=True, capture_output=True)
    return np.asarray(mp.Image.open(png).convert("RGB")).astype(int)


def main():
    work = Path(sys.argv[1])
    work.mkdir(parents=True, exist_ok=True)
    for name, path in (("delivered keeper.yaml", mp.PKG / "art/keeper.yaml"),
                       ("candidate keeper2.yaml", Path(__file__).resolve().parent / "art/keeper2.yaml")):
        spec = yaml.safe_load(path.read_text(encoding="utf-8"))
        legs_only = mp.drop_parts(mp.drop_cotter_but(spec, ["leg_up", "leg_dn"]), mp.OTHERS)
        base_img = render(work, "legs", legs_only)
        footprint = np.abs(base_img - BG).max(axis=2) > 20
        print(f"=== {name} (file key order) ===")
        print(f"  legs footprint px: {int(footprint.sum())}")
        rows = []
        for part, label in (("cotter", "blade"), ("nut", "body"), ("pin", "shaft"), ("pin", "head")):
            variant = copy.deepcopy(legs_only)
            if part not in variant["parts"]:
                variant["parts"][part] = {"boxes": {}}
            variant["parts"][part]["boxes"][label] = copy.deepcopy(spec["parts"][part]["boxes"][label])
            img = render(work, f"legs+{part}.{label}", variant)
            cov = int((footprint & (np.abs(base_img - img).max(axis=2) >= VIS)).sum())
            rows.append((cov, f"{part}.{label}"))
            print(f"  cover by {part + '.' + label:14s}: {cov} px")
        print(f"  largest single coverer: {max(rows)[1]} ({max(rows)[0]} px)")
        print()


if __name__ == "__main__":
    main()
