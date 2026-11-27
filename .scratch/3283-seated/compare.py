"""The short comparison, bound to the two shipped files.

The earlier version of this script was not evidence: it measured a hard-coded list of colours and
wrote a JSON that the gate then trusted, so replacing the delivered PNG with the control's left the
gate green and the comparison describing an image that was no longer there (the supervisor caught
this; receipt `/var/tmp/learn-draw-evidence-binding.NFZ222/receipt.json`).

It is now bound twice over, and the binding is what makes the numbers mean something:

1. **Which colours are the lap** is read from the shipped SVG, by the `data-part` label of each
   `<path>` — `lap-top`, `lap-front`, `lap-crease`. Not from the palette, not from a constant.
2. **How much of it is visible** is counted in the shipped PNG, and the colours found in step 1 are
   the only ones counted. Each record carries both files' SHA-256.

So the record describes a *pair* of files. Swap either one and the numbers move: a black PNG counts
zero, the other variant's PNG counts its own lap, and an SVG with no lap paths counts zero. The gate
recomputes this and compares, so a stale or hand-edited `comparison.json` fails too.

The measurements, each one clause of `PROTOCOL.md`'s acceptance line:

* `lap_px` — visible area of the apron's lap planes. Term 2: the lap is a horizontal mass whose front
  edge is the knee; with the W4 rules off the cloth falls as a curtain and this collapses.
* `lap_top_edge_angle_deg` — slope of that area's upper boundary: what "horizontal" is measured on.
* `lap_front_x_cm`, `lap_lowest_y_cm` — where that area's front corner and lowest point are, in the
  drawing's own centimetres, so the claim can be checked against the knee's declared position.
* `seat_px` — the second claim's pixel count: the mass sits on the seat, so the board shows. It is
  expected to be **equal** in both builds; that is the control's own check that only the lap moved.
"""
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent

# As `build.py`: importing the slice's own modules must not leave `__pycache__` behind.
sys.dont_write_bytecode = True

sys.path.insert(0, str(HERE))
import _bootstrap  # noqa: E402

_bootstrap.add_paths()

from seated import world as W  # noqa: E402

PACKAGES = {"candidate": ("full", HERE / "evidence" / "A-seated-work"),
            "control_w4off": ("w4off", HERE / "evidence" / "control-w4off")}
# The lap's own planes, and (separately) the curtain the control draws instead. They are counted
# apart because the claim is not "more cloth": the control has *more* apron pixels, since its
# curtain is one big fall. The claim is that a horizontal plane with a front edge exists, which is
# a question about which parts are present and what their top edge does — not about area.
LAP_PARTS = ("lap-top", "lap-front", "lap-crease", "lap-lit-edge", "knee-crest", "hem-front")
CURTAIN_PARTS = ("apron-curtain",)
SEAT_PARTS = ("stool-seat", "stool-seat-top")
PATH_RE = re.compile(r'<path\b[^>]*?fill="(#[0-9a-fA-F]{6})"[^>]*?data-part="([^"]+)"'
                     r'|<path\b[^>]*?data-part="([^"]+)"[^>]*?fill="(#[0-9a-fA-F]{6})"')


def svg_fills_for(svg_text, parts):
    """The fills the SVG itself assigns to the named parts. Empty set = the part is not there."""
    out = set()
    for m in PATH_RE.finditer(svg_text):
        fill = m.group(1) or m.group(4)
        part = m.group(2) or m.group(3)
        if part in parts:
            out.add(fill.lower())
    return out


def count_colours(img, fills, tol=3):
    """Pixels whose colour is one of `fills`, with a small tolerance for antialiasing."""
    mask = np.zeros(img.shape[:2], dtype=bool)
    for code in fills:
        c = tuple(int(code.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
        mask |= ((np.abs(img[:, :, 0] - c[0]) <= tol)
                 & (np.abs(img[:, :, 1] - c[1]) <= tol)
                 & (np.abs(img[:, :, 2] - c[2]) <= tol))
    return mask


def top_edge_angle(mask):
    cols = [(x, np.nonzero(mask[:, x])[0].min()) for x in range(mask.shape[1])
            if mask[:, x].any()]
    if len(cols) < 30:
        return None
    a = np.array(cols, dtype=float)
    return round(float(np.degrees(np.arctan(np.polyfit(a[:, 0], a[:, 1], 1)[0]))), 1)


PATH_TAG = re.compile(r"<path\b[^>]*/>")


def mask_of_parts(svg_text, parts, size):
    """The visible area of the named parts, from the shipped SVG's own paths.

    Counting colours in the PNG was wrong and I had to measure it to see why: a part's fill is shared
    (`#223134` is the apron's dark and also the bib, the hip and both thighs), so a colour count
    reports the whole garment, not the lap. Re-rendering the shipped SVG with only the lap's paths
    left in gives the lap's own region, and it is still derived from the shipped bytes — if the SVG
    is swapped, the paths change and so does the mask.
    """
    keep = [tag for tag in PATH_TAG.findall(svg_text)
            if re.search(r'data-part="([^"]+)"', tag)
            and re.search(r'data-part="([^"]+)"', tag).group(1) in parts]
    if not keep:
        return np.zeros((size[1], size[0]), dtype=bool), 0
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size[0]}" height="{size[1]}" '
           f'viewBox="0 0 {size[0]} {size[1]}">' + "".join(keep) + "</svg>")
    with tempfile.TemporaryDirectory(prefix="cmp3283-") as tmp:
        out = Path(tmp) / "filtered.png"
        import limb  # vendored or from the checkout, via _bootstrap
        limb.raster(doc, out, size[0], size[1])
        rgba = np.asarray(Image.open(out).convert("RGBA")).astype(int)
    return rgba[:, :, 3] > 128, len(keep)


def measure(pkg):
    svg_path, png_path = pkg / "artwork.svg", pkg / "artwork.png"
    svg_text = svg_path.read_text(encoding="utf8")
    img = np.asarray(Image.open(png_path).convert("RGB")).astype(int)
    size = (int(img.shape[1]), int(img.shape[0]))
    lap_fills = svg_fills_for(svg_text, LAP_PARTS)
    curtain_fills = svg_fills_for(svg_text, CURTAIN_PARTS)
    seat_fills = svg_fills_for(svg_text, SEAT_PARTS)
    # A part is visible where BOTH are true: the shipped SVG puts that part there, and the shipped
    # PNG actually paints it in one of that part's own fills. Intersecting the two is the whole
    # point — an SVG-only mask would report the lap on a black image (which is exactly what the
    # supervisor's second note caught: `2 cm` on a black frame), and a PNG-only mask cannot tell the
    # lap from the thigh, because they share a fill.
    lap_region, lap_paths = mask_of_parts(svg_text, LAP_PARTS, size)
    lap = lap_region & count_colours(img, lap_fills)
    curtain_region, _ = mask_of_parts(svg_text, CURTAIN_PARTS, size)
    curtain = curtain_region & count_colours(img, curtain_fills)
    seat_region, _ = mask_of_parts(svg_text, SEAT_PARTS, size)
    seat = seat_region & count_colours(img, seat_fills)
    rec = {
        # the presence question the comparison turns on: does this build have a lap plane at all?
        "has_lap_plane": lap_paths > 0 and int(lap.sum()) > 0,
        "lap_paths_in_svg": lap_paths,
        "curtain_px": int(curtain.sum()),
        "svg_sha256": hashlib.sha256(svg_path.read_bytes()).hexdigest(),
        "png_sha256": hashlib.sha256(png_path.read_bytes()).hexdigest(),
        "paper": [int(img.shape[1]), int(img.shape[0])],
        "lap_fills_from_svg": sorted(lap_fills),
        "curtain_fills_from_svg": sorted(curtain_fills),
        "seat_fills_from_svg": sorted(seat_fills),
        "lap_px": int(lap.sum()),
        "lap_top_edge_angle_deg": top_edge_angle(lap),
        "seat_px": int(seat.sum()),
    }
    cols = np.nonzero(lap.any(axis=0))[0]
    rows = np.nonzero(lap.any(axis=1))[0]
    rec["lap_front_x_cm"] = None if not len(cols) else round(float((cols.min() - W.ORIGIN[0]) / W.SCALE), 1)
    rec["lap_lowest_y_cm"] = None if not len(rows) else round(float((W.ORIGIN[1] - rows.max()) / W.SCALE), 1)
    seat_cols = np.nonzero(seat.any(axis=0))[0]
    rec["seat_columns_cm"] = ([] if not len(seat_cols) else
                              [round(float((seat_cols.min() - W.ORIGIN[0]) / W.SCALE), 1),
                               round(float((seat_cols.max() - W.ORIGIN[0]) / W.SCALE), 1)])
    return rec


def measure_all():
    return {name: measure(pkg) for name, (_v, pkg) in PACKAGES.items()}


def main():
    rows = measure_all()
    print(json.dumps(rows, indent=2))
    (HERE / "evidence" / "comparison.json").write_text(json.dumps(rows, indent=2) + "\n",
                                                       encoding="utf8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
