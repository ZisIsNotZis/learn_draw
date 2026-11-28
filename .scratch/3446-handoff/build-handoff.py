#!/usr/bin/env python3
"""Build the picture: cel pieces -> the project's depth engine -> one SVG -> one PNG through librsvg.

    .venv/bin/python .scratch/3446-handoff/build-handoff.py --out OUTDIR

Writes OUTDIR/artwork.svg, OUTDIR/artwork.png and OUTDIR/build-report.json. Reads no image and needs
no browser: `vendor/limb.raster` goes librsvg-2 -> cairo. The order of the calls in `assemble()` is
NOT the paint order — every piece carries one depth and `vendor/vector_visibility` decides what
covers what.

The report is the point of this file. Each of the brief's three questions is restated as a number in
`handoff/checks.py`, computed from the same joints the drawing is built from, and the build REFUSES
to write a PNG when one of them is false:

  who bears it    -> A leans back, both hands under the beam, the beam against his chest
  who steadies    -> B is vertical and his palm is ON TOP of the beam, not under it
  where it goes   -> the beam's underside is 4 cm above the trestle's saddle, which is under its
                     own end, and the axis tips that way
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "vendor"))

from vector_visibility import visible_regions  # noqa: E402

import limb  # noqa: E402

if os.environ.get("HANDOFF_FORCE_NO_RASTERISER"):
    # verify.py's negative control: the SVG is composed and the PNG step then fails because the
    # rasteriser's libraries cannot be found. Nothing else is short-circuited — the published slice
    # measured that an early raise tests only "the build honours a flag", not the real path.
    limb.find_library = lambda name: None

from limb import raster  # noqa: E402

from handoff import world as W  # noqa: E402
from handoff.cel import Cel  # noqa: E402
from handoff import carrier, checks, props, receiver  # noqa: E402

TITLE = "Lowering a beam onto a trestle: one person carries it, one steadies it"
BACKGROUND = "#23272a"


def assemble():
    cel = Cel()
    props.room(cel)
    props.beam_shadow(cel)
    props.rack(cel)
    props.trestle(cel)
    props.beam(cel)
    receiver.legs(cel)
    receiver.trunk(cel)
    b_arms = receiver.arms(cel)
    receiver.head(cel)
    receiver.hands(cel, b_arms)
    carrier.legs(cel)
    carrier.trunk(cel)
    a_arms = carrier.arms(cel)
    carrier.head(cel)
    carrier.hands(cel, a_arms)
    return cel, a_arms, b_arms


def svg_of(cel):
    parts, seen = [], 0
    for path, colour, part in visible_regions(cel.faces):
        seen += 1
        parts.append(f'<path fill="{colour}" d="{path}" data-part="{part}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W.PAPER_W}" height="{W.PAPER_H}" '
            f'viewBox="0 0 {W.PAPER_W} {W.PAPER_H}">'
            f'<rect width="100%" height="100%" fill="{BACKGROUND}"/>{"".join(parts)}</svg>', seen)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    cel, a_arms, b_arms = assemble()
    svg, paths = svg_of(cel)
    geo = checks.geometry(a_arms, b_arms)

    bad = checks.problems(geo)
    if bad:
        for p in bad:
            print(f"build-handoff.py: REFUSED -- {p}", file=sys.stderr)
        return 2

    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    svg_path = out / "artwork.svg"
    svg_path.write_text(svg, encoding="utf8")
    png_path = out / "artwork.png"
    if png_path.exists() and not png_path.is_file():
        print(f"build-handoff.py: NO PNG WAS WRITTEN. {png_path} exists and is not a file; the SVG "
              f"was written, nothing was overwritten.", file=sys.stderr)
        return 1
    try:
        raster(svg, png_path, W.PAPER_W, W.PAPER_H)
    except Exception as exc:
        text = str(exc)
        missing = "undefined symbol" in text or "cannot open shared object" in text
        print("", file=sys.stderr)
        if missing:
            print("build-handoff.py: CANNOT MAKE THE PNG -- librsvg-2 (which needs cairo) is not "
                  "available to this Python. The SVG was written; no PNG was made.\n"
                  "  to fix: sudo apt install librsvg2-2 libcairo2   (Debian/Ubuntu)\n"
                  "          sudo dnf install librsvg2 cairo          (Fedora)", file=sys.stderr)
        else:
            print(f"build-handoff.py: NO PNG WAS WRITTEN ({type(exc).__name__}: "
                  f"{text.strip() or 'no message'}).", file=sys.stderr)
        print(f"  written so far  : {svg_path}", file=sys.stderr)
        return 1

    report = {
        "title": TITLE,
        "svg_sha256": hashlib.sha256(svg_path.read_bytes()).hexdigest(),
        "png_sha256": hashlib.sha256(png_path.read_bytes()).hexdigest(),
        "pieces": len(cel.log),
        "faces": len(cel.faces),
        "visible_paths": paths,
        **geo,
    }
    (out / "build-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")
    print(json.dumps({k: report[k] for k in ("pieces", "faces", "visible_paths",
                                             "svg_sha256", "png_sha256")}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
