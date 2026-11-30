"""Measure how much of the split pin actually reaches the screen (RESULT.md section 4).

This is the instrument behind section 4's numbers. It is NOT one of the prereg gates --
the gates are one_body.py (pixels), visible_face.py (geometry) and negative_control.sh.
This script exists because those three can all pass while the cotter is still not
readable as one piece, which is the finding of this slice.

Method and the two traps it avoids (both of which caught me, see RESULT.md section 10):

  * exact-fill counting is not visibility. A box's faces are shaded differently, so
    counting one fill colour counts one FACE. #8a5a2c covers only 169 px of the delivered
    image, yet the blade accounts for 3304 px of it. Measure the SILHOUETTE instead.
  * a difference threshold of >0 counts 1-unit antialiasing shifts across the whole
    canvas, which stretches every bbox to the frame edge. Use >= 8 per channel.

The camera is verified pinned across variants (the plate's exact-fill bbox is
x[100,161] y[138,358] in every render), so a removal-diff measures real replaced pixels.

usage: measure_occlusion.py   (from anywhere; takes a few renders, writes only to .tmp/)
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
COTTER = {"cotter": ["blade", "leg_up", "leg_dn"]}
OTHERS = {"pin": ["head", "shaft"], "nut": ["body"]}
VISIBLE = 8.0


def render(work, tag, drop):
    spec = yaml.safe_load(yaml_src.read_text(encoding="utf-8"))
    for part, labels in drop.items():
        for label in labels:
            spec["parts"][part]["boxes"].pop(label, None)
        if not spec["parts"][part]["boxes"]:
            spec["parts"].pop(part)
    yml, svg, png = work / f"{tag}.yaml", work / f"{tag}.svg", work / f"{tag}.png"
    yml.write_text(yaml.safe_dump(spec, sort_keys=True), encoding="utf-8")
    subprocess.run([py, "scripts/draw.py", "assemble", str(yml), "-o", str(svg)],
                   cwd=repo, check=True, capture_output=True)
    subprocess.run([py, "scripts/draw.py", "render", str(svg), "--size", "720x400",
                    "-o", str(png)], cwd=repo, check=True, capture_output=True)
    return np.asarray(Image.open(png).convert("RGB")).astype(int)


def bbox(mask):
    ys, xs = np.nonzero(mask)
    return f"x[{xs.min():3d},{xs.max():3d}] y[{ys.min():3d},{ys.max():3d}]"


def main():
    work = Path(tempfile.mkdtemp(prefix="keeper-occ."))
    try:
        silhouette = np.abs(render(work, "cotter_only", OTHERS) - BG).max(axis=2) > 20
        full = render(work, "full", {})

        print(f"cotter silhouette: {int(silhouette.sum())} px  {bbox(silhouette)}")
        print("  (the split pin with every other box removed: its whole footprint)")

        # Brown spans rows with ONE gap -> the pin reads as two groups, not one piece.
        brown = ((full[:, :, 0] - full[:, :, 2] > 40) & (full[:, :, 0] > 90)
                 & (full[:, :, 1] - full[:, :, 2] > 15))
        rows = sorted(set(np.nonzero(brown)[0]))
        gaps = [(a, b) for a, b in zip(rows, rows[1:]) if b - a > 1]
        spans = [f"y[{a},{b}]" for a, b in gaps]
        print(f"\nbrown rows {rows[0]}..{rows[-1]}; vertical gaps: {spans or 'none'}")

        # Front-most vs painted over, then identify the occluder by removal.
        print("\npainted-over cotter px, by what is removed:")
        for suspect, drop in (("nothing (delivered)", {}),
                              ("nut", {"nut": ["body"]}),
                              ("shaft", {"pin": ["shaft"]}),
                              ("head", {"pin": ["head"]})):
            base = render(work, f"base-{suspect[:4]}", drop)
            without = render(work, f"noco-{suspect[:4]}", {**drop, **COTTER})
            front = np.abs(base - without).max(axis=2) >= VISIBLE
            hidden = silhouette & ~front
            rowset = sorted(set(np.nonzero(hidden)[0]))
            span = f"y[{rowset[0]},{rowset[-1]}]" if rowset else "-"
            print(f"  without {suspect:18s} front-most {int(front.sum()):6d}  "
                  f"painted over {int(hidden.sum()):6d}  {span}")

        # Which colours paint over the cotter, i.e. name the occluder.
        without = render(work, "nocotter", COTTER)
        hidden = silhouette & ~(np.abs(full - without).max(axis=2) >= VISIBLE)
        px = full[hidden]
        colours = sorted(((int((px == np.array(c)).all(axis=1).sum()), tuple(int(v) for v in c))
                          for c in np.unique(px.reshape(-1, 3), axis=0)), reverse=True)[:4]
        print("\ncolours painted over the cotter (px, RGB):")
        for n, c in colours:
            print(f"  {n:5d}  {c}")
        print("\nReading: the delivered image loses the pin's crossing to the ring's front")
        print("face plus the shaft's side. The gate set passes; the drawing does not read.")
    finally:
        subprocess.run(["rm", "-rf", "--", str(work)])


if __name__ == "__main__":
    main()
