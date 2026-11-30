"""RESULT.md section 8: is visibility invariant to YAML key order? (zero browser, SVG layer)

Nothing here renders a PNG. `assemble.compile_svg()` turns the scene into one compound
path per (component, colour); a part's filled region is the UNION of its subpaths, so
area is measured by rasterising that part alone and dividing by SS*SS. Summing the
absolute area of each subpath would double-count overlaps and is NOT what this does.

Usage (from the repo root, with the project venv):
    .venv/bin/python .scratch/4482-cotter-front/measure_order.py

Expected readings are tabulated in RESULT.md section 8.1 (shipped) and 8.2 (candidate).
Absolute pixel counts are not comparable to chrome-rendered PNG counts; comparisons
BETWEEN key orders are valid because every order passes through one instrument.
"""
import copy
import hashlib
import re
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

SHIPPED = REPO / ".scratch/4444-keeper/art/keeper.yaml"
CANDIDATE = HERE / "art/keeper2.yaml"
W, H = 720, 400
SS = 4
PATH_RE = re.compile(r'<path id="face-\d+" data-part="([^"]+)" fill="([^"]+)" d="([^"]+)"/>')


def parse_paths(svg):
    out = {}
    for part, _fill, d in PATH_RE.findall(svg):
        polys = []
        for sub in d.split("M ")[1:]:
            pts = []
            for tok in re.split(r"[LZ] ?", sub):
                tok = tok.strip()
                if not tok:
                    continue
                x, y = tok.split()[:2]
                pts.append((float(x), float(y)))
            if len(pts) >= 3:
                polys.append(pts)
        out.setdefault(part, []).extend(polys)
    return out


def union_px(polys):
    img = Image.new("1", (W * SS, H * SS), 0)
    dr = ImageDraw.Draw(img)
    for p in polys:
        dr.polygon([(x * SS, y * SS) for x, y in p], fill=1)
    return int(np.asarray(img, dtype=bool).sum()) // (SS * SS)


def components(mask, min_px=50):
    h, w = mask.shape
    seen = np.zeros_like(mask, dtype=bool)
    sizes = []
    for y0, x0 in zip(*np.nonzero(mask)):
        if seen[y0, x0]:
            continue
        stack, n = [(y0, x0)], 0
        seen[y0, x0] = True
        while stack:
            y, x = stack.pop()
            n += 1
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
        if n >= min_px:
            sizes.append(n)
    return sorted(sizes, reverse=True)


def reorder(spec, part_order=None, box_order=None):
    out = copy.deepcopy(spec)
    parts = out["parts"]
    if part_order:
        out["parts"] = {k: parts[k] for k in part_order}
    if box_order:
        for name, order in box_order.items():
            boxes = out["parts"][name]["boxes"]
            out["parts"][name]["boxes"] = {k: boxes[k] for k in order}
    return out


def variants(spec):
    parts = list(spec["parts"])
    boxes = {n: list(p["boxes"]) for n, p in spec["parts"].items()}
    yield "file order", copy.deepcopy(spec)
    yield "parts alpha", reorder(spec, sorted(parts))
    yield "parts reverse", reorder(spec, sorted(parts, reverse=True))
    yield "boxes alpha", reorder(spec, None, {n: sorted(b) for n, b in boxes.items()})
    yield "boxes reverse", reorder(spec, None, {n: sorted(b, reverse=True) for n, b in boxes.items()})
    zt = sorted(parts, key=lambda n: min(b.get("at", [0, 0, 0])[2]
                                        for b in spec["parts"][n]["boxes"].values()))
    yield "parts z-layered", reorder(spec, zt)
    yield "all alpha", reorder(spec, sorted(parts), {n: sorted(b) for n, b in boxes.items()})
    yield "all reverse", reorder(spec, sorted(parts, reverse=True),
                                 {n: sorted(b, reverse=True) for n, b in boxes.items()})
    if "cotter" in boxes:
        b = boxes["cotter"]
        yield "cotter reversed", reorder(spec, None, {"cotter": list(reversed(b))})
        yield "legs before blade", reorder(
            spec, None, {"cotter": [x for x in b if x != "blade"] + ["blade"]})


def occluder(spec):
    """Net leg pixels this part alone accounts for in the FULL scene (remove-one)."""
    by = parse_paths(assemble.compile_svg(spec))
    legs_full = raster(by.get("cotter.leg_up", []) + by.get("cotter.leg_dn", []))
    out = {}
    for pn in ("nut", "pin"):
        s2 = copy.deepcopy(spec)
        s2["parts"].pop(pn)
        b2 = parse_paths(assemble.compile_svg(s2))
        out[pn] = int((raster(b2.get("cotter.leg_up", []) + b2.get("cotter.leg_dn", []))
                       & ~legs_full).sum())
    s2 = copy.deepcopy(spec)
    s2["parts"]["cotter"]["boxes"].pop("blade")
    b2 = parse_paths(assemble.compile_svg(s2))
    out["blade"] = int((raster(b2.get("cotter.leg_up", []) + b2.get("cotter.leg_dn", []))
                        & ~legs_full).sum())
    return out


def raster(polys):
    img = Image.new("1", (W, H), 0)
    dr = ImageDraw.Draw(img)
    for p in polys:
        dr.polygon(p, fill=1)
    return np.asarray(img, dtype=bool)


def sweep(path, label):
    src = yaml.safe_load(path.read_text(encoding="utf-8"))
    print(f"\n{'='*78}\n{label}: {path.name}\n{'='*78}")
    svg = assemble.compile_svg(copy.deepcopy(src))
    print(f"  parser check: {len(re.findall(r'M ', svg))} subpaths in SVG, "
          f"{sum(len(v) for v in parse_paths(svg).values())} parsed")
    parts = sorted(parse_paths(svg))
    print("\n  order                  " + " ".join(f"{p.split('.')[-1]:>9s}" for p in parts)
          + "   segs  occluder  svg")
    top = {}
    for name, spec in variants(src):
        s = assemble.compile_svg(spec)
        by = parse_paths(s)
        cot = raster(sum((v for k, v in by.items() if k.startswith("cotter.")), []))
        segs = len(components(cot))
        occ = occluder(spec)
        who = max(occ.items(), key=lambda t: t[1])[0]
        top[who] = top.get(who, 0) + 1
        print(f"  {name:22s} " + " ".join(f"{union_px(by.get(p, [])):9d}" for p in parts)
              + f"   {segs:4d}  {who:8s}  {hashlib.sha256(s.encode()).hexdigest()[:10]}")
    print(f"\n  largest-occluder tally across orders: {top}")


if __name__ == "__main__":
    for p, lab in ((SHIPPED, "SHIPPED keeper"), (CANDIDATE, "CANDIDATE keeper2")):
        sweep(p, lab)
