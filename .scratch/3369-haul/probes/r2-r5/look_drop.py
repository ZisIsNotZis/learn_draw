#!/usr/bin/env python3
"""Render the frame with one named piece removed, into ./look/drop-<name>/artwork.png.

    ../../.venv/bin/python look_drop.py b-arm-near b-jacket b-arm-far

Why: a colour mask cannot tell B's sleeve from B's jacket (same swatch), and reading the source tells
you what was *intended*, not what covers what after the depth pass. Deleting one piece and looking is
the only cheap way to attribute a silhouette. Writes only under ./look/.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "vendor"))


def main():
    names = sys.argv[1:]
    if not names:
        return 2
    spec = importlib.util.spec_from_file_location("build_haul", HERE / "build-haul.py")
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)

    orig = build.assemble

    def without():
        cel, x, y = orig()
        cel.faces = [f for f in cel.faces if f[2] not in names]
        return cel, x, y

    build.assemble = without
    out = HERE / "look" / ("drop-" + "-".join(n.replace("b-", "").replace("a-", "A") for n in names))
    out.mkdir(parents=True, exist_ok=True)
    cel, _, _ = build.assemble()
    svg, paths = build.svg_of(cel)
    (out / "artwork.svg").write_text(svg, encoding="utf8")
    from limb import raster
    raster(svg, out / "artwork.png", build.W.PAPER_W, build.W.PAPER_H)
    print(f"dropped {names} -> {out/'artwork.png'} ({paths} visible paths)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
