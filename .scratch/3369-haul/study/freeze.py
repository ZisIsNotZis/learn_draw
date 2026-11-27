#!/usr/bin/env python3
"""Freeze one study variant into study/evidence/<name>/ with its own build report.

    .venv/bin/python .scratch/3369-haul/study/freeze.py v5

Same contract as the scene's `evidence/rN/`: two files that must reproduce byte for byte, plus a
report recording what they are and which cues the build had on. A reviewer can then check the
frozen bytes against a rebuild instead of trusting the copy on screen.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "vendor"))
sys.dont_write_bytecode = True

from limb import raster  # noqa: E402
from plane import PAPER_H, PAPER_W  # noqa: E402
import scene  # noqa: E402


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "v5"
    out = HERE / "evidence" / name
    out.mkdir(parents=True, exist_ok=True)
    cel = scene.build(scene.VARIANTS[name])
    svg, seen = cel.svg("#5d625c")
    (out / "artwork.svg").write_text(svg, encoding="utf8")
    raster(svg, out / "artwork.png", PAPER_W, PAPER_H)
    report = dict(
        variant=name, cues=scene.VARIANTS[name], paper=[PAPER_W, PAPER_H],
        scale_px_per_cm=2.6, faces=len(cel.faces), visible_paths=seen,
        svg_sha256=sha(out / "artwork.svg"), png_sha256=sha(out / "artwork.png"),
        pieces=[list(e) for e in cel.log],
    )
    (out / "build-report.json").write_text(json.dumps(report, indent=1), encoding="utf8")
    print(f"{name}: {PAPER_W}x{PAPER_H} {report['svg_sha256'][:12]} / {report['png_sha256'][:12]}")


if __name__ == "__main__":
    main()
