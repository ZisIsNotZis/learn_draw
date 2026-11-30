"""RESULT.md section 8.3: is the coplanar bias the cause of the key-order dependence?

scripts/vector_visibility.py is NOT edited. Its visible_fragments() is copied here
verbatim with the bias made a parameter, and only the copy is exercised. If this drifts
from the original the readings in RESULT.md section 8.3 no longer apply -- the point of
copying rather than importing is that the repo file stays untouched.

Prediction, stated before the numbers were produced: if the bias is the cause, order
dependence must collapse when the bias is pushed below the between-face depth differences.
It does, at 1e-30: blade 3073 vs 1527 (file order vs boxes-reverse) becomes 1524 vs 1526.

usage: .venv/bin/python .scratch/4482-cotter-front/measure_bias.py
"""
import copy
import hashlib
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import assemble  # noqa: E402
import vector_visibility as vv  # noqa: E402
from measure_order import parse_paths, variants  # noqa: E402

SHIPPED = REPO / ".scratch/4444-keeper/art/keeper.yaml"
CANDIDATE = HERE / "art/keeper2.yaml"
W, H = 720, 400
SS = 4


def fragments_with(faces, bias_mag):
    """Verbatim copy of vv.visible_fragments, with `bias` as a parameter."""
    prepared = []
    for tri, color, component in faces:
        plane = vv.depth_plane(tri)
        if plane is not None:
            prepared.append((tri, color, component, plane, vv.bbox(tri)))
    for index, (tri, color, component, plane, box) in enumerate(prepared):
        fragments = [list(tri)]
        for other_index, (other, _, _, other_plane, other_box) in enumerate(prepared):
            if (other_index == index or not vv.overlaps(box, other_box)
                    or not vv._positive_area_overlap(tri, other)):
                continue
            da = other_plane[0] - plane[0]
            db = other_plane[1] - plane[1]
            dc = other_plane[2] - plane[2]
            bias = bias_mag if other_index < index else -bias_mag
            cutter = vv.line_clip(list(other),
                                  lambda p: da * p[0] + db * p[1] + dc + bias, True)
            if len(cutter) < 3:
                continue
            nxt = []
            cut_box = vv.bbox(cutter)
            for frag in fragments:
                if vv.overlaps(vv.bbox(frag), cut_box):
                    nxt.extend(vv.subtract_convex(frag, cutter))
                else:
                    nxt.append(frag)
            fragments = nxt
            if not fragments:
                break
        for frag in fragments:
            yield frag, color, component


def svg_for(spec, bias_mag):
    width, height, _bg, _ = assemble.scene(copy.deepcopy(spec))
    _, _, _, faces = assemble.scene(copy.deepcopy(spec))
    groups = {}
    for polygon, color, component in fragments_with(faces, bias_mag):
        groups.setdefault((component, color), []).append(polygon)
    rows = [f'<svg width="{width}" height="{height}">']
    i = 0
    for (component, color), polygons in groups.items():
        path = vv._compound_path(polygons)
        if path:
            rows.append(f'<path id="face-{i}" data-part="{component}" fill="{color}" d="{path}"/>')
            i += 1
    rows.append("</svg>")
    return "\n".join(rows)


def union(polys):
    img = Image.new("1", (W * SS, H * SS), 0)
    dr = ImageDraw.Draw(img)
    for p in polys:
        dr.polygon([(x * SS, y * SS) for x, y in p], fill=1)
    return int(np.asarray(img, dtype=bool).sum()) // (SS * SS)


def main():
    for path, label in ((SHIPPED, "SHIPPED keeper"), (CANDIDATE, "CANDIDATE keeper2")):
        src = yaml.safe_load(path.read_text(encoding="utf-8"))
        print(f"\n{'='*76}\n{label}\n{'='*76}")
        print(f"  {'bias':>9s} {'distinct':>9s} {'blade/file':>11s} {'blade/rev':>10s} "
              f"{'leg_up/file':>12s} {'leg_up/rev':>11s}")
        for bias in (1e-5, 1e-3, 1e-1, 1.0, 1e-30):
            hashes, vals = set(), {}
            for name, spec in variants(src):
                svg = svg_for(spec, bias)
                hashes.add(hashlib.sha256(svg.encode()).hexdigest())
                if name in ("file order", "boxes reverse"):
                    by = parse_paths(svg)
                    vals[name] = (union(by.get("cotter.blade", [])),
                                  union(by.get("cotter.leg_up", [])))
            f, r = vals["file order"], vals["boxes reverse"]
            print(f"  {bias:9.0e} {len(hashes):9d} {f[0]:11d} {r[0]:10d} {f[1]:12d} {r[1]:11d}")


if __name__ == "__main__":
    main()
