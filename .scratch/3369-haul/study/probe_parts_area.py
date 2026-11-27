"""How many pixels does each PIECE of the grip actually keep, after the depth engine?

WHY. Ten revisions of hand tuning have all been judged on the composite PNG, where a piece that is
drawn and a piece that is covered look identical. `probe_edge_seen.py` measures the RESULT; this
measures the CAUSE, per named piece, and it is the only way to tell "the fingers are in the wrong
place" from "the fingers are behind the palm".

Reading `parts_grip.hand()` depth by depth, the finger capsules are emitted at `base + 0.36` while
the mitt silhouette is at `base + 0.40` -- i.e. the fingers are 0.04 BEHIND the palm they are
supposed to be lying on. If that is true in the render, no geometry fix can ever make them visible,
and every "no finger separation" verdict from r6 to r10 has the same single cause.

Usage: .venv/bin/python study/probe_parts_area.py [rev ...]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLICE = HERE.parent
sys.path.insert(0, str(SLICE))
sys.path.insert(0, str(SLICE / "vendor"))

import numpy as np  # noqa: E402

from haul import world as W  # noqa: E402
from haul import parts_a, parts_b, parts_load, parts_stair  # noqa: E402
from haul.cel import Cel  # noqa: E402
from vector_visibility import visible_regions  # noqa: E402


def areas():
    cel = Cel()
    parts_stair.ground(cel)
    parts_stair.wall(cel)
    parts_stair.flight(cel)
    parts_load.shadow(cel)
    parts_b.boots(cel)
    parts_b.legs(cel)
    parts_b.body(cel)
    parts_b.arms_and_grip(cel)
    parts_b.head(cel)
    parts_load.load(cel)
    parts_a.boots(cel)
    parts_a.legs(cel)
    parts_a.body(cel)
    parts_a.arms_and_grip(cel)
    parts_a.head(cel)
    out = {}
    for path, colour, part in visible_regions(cel.faces):
        # poly_area of the emitted path is not exposed; count path command area by shoelace over
        # the SVG path's numeric pairs is unnecessary — `visible_regions` already drops fully
        # covered faces, so counting HOW MANY faces survive per part is the sharp signal.
        out[part] = out.get(part, 0) + 1
    return out, len(cel.faces), len(cel.log)


def main():
    vis, faces, pieces = areas()
    keys = sorted(k for k in vis if "-" in k and any(p in k for p in
                                                     ("hand", "finger", "thumb", "nail",
                                                      "knuckle", "grip")))
    print(f"{faces} faces, {pieces} pieces emitted; {sum(vis.values())} visible faces")
    for k in keys:
        print(f"  {k:24s} visible faces {vis[k]:3d}")
    print("\nevery part whose visible face count is 0 is a piece the reader never sees.")
    print("(a part absent from this list kept no faces at all)")


if __name__ == "__main__":
    main()
