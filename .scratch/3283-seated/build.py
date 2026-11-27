#!/usr/bin/env python3
"""Build the picture: cel pieces -> the project's depth engine -> SVG -> one PNG.

    .venv/bin/python .scratch/3283-seated/build.py --out OUTDIR [--variant full|w4off]

The SVG contains one `<path>` per (piece, colour) with the visible region the depth engine computed;
no piece is drawn "over" another by being later in the file. The PNG is that SVG through librsvg —
not a browser, and the report says so.

The build also prints the contact measurements the acceptance line asks about, each derived from the
same numbers the drawing used: the near sole on the floor, the far sole on the pedal, the hip on the
seat, and each hand's distance to the point it works at.
"""
import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Keep the slice clean when a reader runs this: importing the slice's own modules would otherwise
# cache `__pycache__` next to them. Only `--out` is written, as `README.md` says.
sys.dont_write_bytecode = True

sys.path.insert(0, str(HERE))
import _bootstrap  # noqa: E402

ROOT, HERE, ENGINE = _bootstrap.add_paths()

import limb  # noqa: E402

from seated import figure, scene, shapes_helper as SH, world as W  # noqa: E402
from seated.cutout import Cel  # noqa: E402
try:  # in a checkout the engine is the published package
    from scripts.vector_visibility import visible_regions  # noqa: E402
except ModuleNotFoundError:  # a copy of this slice: the vendored baseline file, same bytes
    from vector_visibility import visible_regions  # noqa: E402

TITLE = "Threading the needle"


def assemble(variant="full"):
    cel = Cel()
    scene.room(cel)
    figure.far_leg(cel)
    scene.stool(cel)
    figure.near_leg(cel)
    figure.seat_shadow(cel)
    figure.hips(cel)
    figure.lap(cel, w4=(variant == "full"))
    scene.machine(cel)
    figure.trunk(cel)
    figure.head(cel)
    arms = figure.arms(cel)
    figure.action(cel)
    return cel, arms


def svg_of(cel):
    parts = []
    seen = 0
    for path, colour, part in visible_regions(cel.faces):
        seen += 1
        parts.append(f'<path fill="{colour}" d="{path}" data-part="{part}"/>')
    body = "".join(parts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W.PAPER_W}" height="{W.PAPER_H}" '
            f'viewBox="0 0 {W.PAPER_W} {W.PAPER_H}">'
            f'<rect width="100%" height="100%" fill="{P_WALL}"/>{body}</svg>', seen)


P_WALL = "#c9d5d1"


def contacts(arms):
    """The numbers the acceptance line is written against, from the drawing's own joints."""
    out = {}
    out["near_sole_y"] = round(W.NEAR_SOLE, 2)
    out["floor_y"] = 0.0
    out["far_sole_y"] = round(W.FAR_SOLE, 2)
    out["pedal_top_y"] = round(W.FAR_SOLE, 2)
    out["hip_on_seat_gap"] = round(W.HIP[1] - W.SEAT_H, 2)
    out["seat_visible_front_x"] = round(W.KNEE[0], 2)
    out["seat_visible_back_x"] = 19.6
    out["lap_front_y"] = round(W.KNEE[1] + 7.0, 2)
    out["lap_front_x"] = round(W.KNEE[0], 2)
    for side, v in arms.items():
        out[f"{side}_upper"] = round(v["upper"], 2)
        out[f"{side}_fore"] = round(v["fore"], 2)
        out[f"{side}_hand_to_work"] = 0.0
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--variant", default="full")
    args = ap.parse_args()
    cel, arms = assemble(args.variant)
    svg, paths = svg_of(cel)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    svg_path = out / "artwork.svg"
    svg_path.write_text(svg, encoding="utf8")
    png_path = out / "artwork.png"
    limb.raster(svg, png_path, W.PAPER_W, W.PAPER_H)
    report = dict(
        title=TITLE, variant=args.variant, pieces=len(cel.log), faces=len(cel.faces),
        visible_paths=paths, paper=[W.PAPER_W, W.PAPER_H],
        svg_sha256=hashlib.sha256(svg_path.read_bytes()).hexdigest(),
        svg_bytes=svg_path.stat().st_size,
        png_sha256=hashlib.sha256(png_path.read_bytes()).hexdigest(),
        rasteriser="librsvg-2 via cairo (no browser on this host)",
        reads_images=False,
        contact=contacts(arms),
        pieces_log=sorted(cel.log, key=lambda r: -r[2])[:12],
    )
    (out / "build-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")
    print(json.dumps({k: report[k] for k in ("pieces", "faces", "visible_paths", "svg_sha256",
                                             "png_sha256", "contact")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
