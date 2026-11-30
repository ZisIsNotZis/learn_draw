"""Per-group occlusion probe for #4444 (throws away; writes only to .tmp/).

Answers one question the slice's §4 numbers do not: of the cotter's two visually
separate pieces (the two legs, and the cross blade), how much of each reaches the
screen, and what paints over the rest?

Method, and the two traps it must not repeat (both are in RESULT §10):

  * A group's footprint is measured from a scene containing ONLY that group. Dropping
    the other parts but leaving the rest of `cotter` in place silently folds the blade
    into the "legs" footprint -- that mistake made an earlier run report 14827 px for
    both groups, which is the whole cotter three times over.
  * Front-most is measured by removing the group from the delivered scene and counting
    pixels that change by >= 8 per channel. Exact-fill counting is not visibility: a box
    shades each face differently, so one fill colour counts one face, not one part.

usage: probe_groups.py   (from anywhere)
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _repo

repo = Path(_repo.scripts_dir()).parent
pkg = repo / ".scratch/4444-keeper"
yaml_src = pkg / "art/keeper.yaml"
py = sys.executable
BG = np.array([0xe9, 0xed, 0xef])
VIS = 8.0

OTHERS = {"pin": ["head", "shaft"], "nut": ["body"]}
GROUPS = {
    "cotter.legs": ["leg_up", "leg_dn"],
    "cotter.blade": ["blade"],
}
ALL_COTTER = ["blade", "leg_up", "leg_dn"]


def render(work, tag, drop):
    spec = yaml.safe_load(yaml_src.read_text(encoding="utf-8"))
    for part, labels in drop.items():
        for label in labels:
            spec["parts"][part]["boxes"].pop(label, None)
        if not spec["parts"].get(part, {}).get("boxes"):
            spec["parts"].pop(part, None)
    yml, svg, png = work / f"{tag}.yaml", work / f"{tag}.svg", work / f"{tag}.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=True), encoding="utf-8")
    subprocess.run([py, "scripts/draw.py", "assemble", str(yml), "-o", str(svg)],
                   cwd=repo, check=True, capture_output=True)
    subprocess.run([py, "scripts/draw.py", "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=repo, check=True, capture_output=True)
    return np.asarray(Image.open(png).convert("RGB")).astype(int)


def main():
    work = Path(tempfile.mkdtemp(prefix="keeper-groups."))
    try:
        full = render(work, "full", {})
        for name, keep in GROUPS.items():
            part, label = name.split(".")
            drop_inside = [l for l in ALL_COTTER if l not in keep]
            alone = render(work, f"only-{label}", {**OTHERS, part: drop_inside})
            footprint = np.abs(alone - BG).max(axis=2) > 20

            without = render(work, f"without-{label}", {part: keep})
            front = np.abs(full - without).max(axis=2) >= VIS
            hidden = footprint & ~front

            rows = sorted(set(np.nonzero(hidden)[0]))
            span = f"y[{rows[0]},{rows[-1]}]" if rows else "-"
            print(f"\n{name}: footprint {int(footprint.sum())} px  "
                  f"front-most {int(front.sum())} px  painted over {int(hidden.sum())} px  {span}")

            px = full[hidden]
            if len(px):
                uniq, cnt = np.unique(px.reshape(-1, 3), axis=0, return_counts=True)
                top = sorted(zip([int(c) for c in cnt],
                                 [tuple(int(v) for v in u) for u in uniq]), reverse=True)[:3]
                for n, c in top:
                    print(f"    over it: {n:5d} px  RGB{c}")
        print("\nReading: the blade is the piece that gets painted over; the legs are the")
        print("pieces that stay visible but read as two separate blocks.")
    finally:
        subprocess.run(["rm", "-rf", "--", str(work)])


if __name__ == "__main__":
    main()
