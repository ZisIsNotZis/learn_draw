"""The picture, as cel pieces in the drawing plane.

Read this file top to bottom as the picture is built: room, floor, stool, the machine, then the
figure from the far side forward. The *order of the calls* is not the painting order — every piece
carries a depth from `world.D`, and `scripts/vector_visibility` decides what covers what. The order
here is only how a person would lay the cut-outs on a table.

The machine is drawn as one silhouette with a known anatomy, because that is the only way a machine
reads: a stand on the floor, a bed, an arm rising over the bed, a head at the arm's end holding the
needle down to the cloth, and a handwheel at the head's side where a hand goes.
"""
import math

import numpy as np

from . import palette as P
from . import shapes_helper as SH
from . import world as W
from .cutout import Cel, arc, blob, sharp, smooth, taper


def ink_of(c, k=0.46):
    return SH.shade(c, k)


def room(cel):
    wall, floor = P.WALL[1], P.FLOOR[1]
    cel.piece("wall", [(-260, -6), (260, -6), (260, 200), (-260, 200)], W.D["wall"], wall,
              shade=None, ink=None)
    cel.piece("baseboard", [(-260, 0.6), (260, 0.6), (260, 4.4), (-260, 4.4)],
              W.D["baseboard"], SH.shade(wall, 0.88), shade=None, ink=None)
    cel.piece("floor", [(-260, -6), (260, -6), (260, 0.7), (-260, 0.7)], W.D["floor"], floor,
              shade=None, ink=None)
    # The window's light on the wall behind her: the picture's only large light shape, and the
    # reason the key comes from the left. It is drawn as two panes, so it reads as a window and
    # not as a stain, and its angle matches the floor patch below it.
    for i, (x0, x1) in enumerate(((-108.0, -76.0), (-73.0, -41.0))):
        cel.piece(f"window-pane-{i}", [(x0, 132.0), (x1, 132.0), (x1, 74.0), (x0, 74.0)],
                  W.D["wall"] + 0.2, SH.shade(wall, 1.30), ink=None)
    cel.piece("window-frame", [(-111.0, 135.0), (-38.0, 135.0), (-38.0, 71.0), (-111.0, 71.0)],
              W.D["wall"] + 0.1, SH.shade(wall, 0.82), ink=None)
    # The light the window throws on the boards: a band lying ON the floor, so it is drawn inside
    # the floor's own thin slab and only shifts its value. A patch with height (the first attempt)
    # stood up off the boards and read as a rug.
    cel.piece("floor-light", [(-100.0, 0.72), (-44.0, 0.72), (-46.0, 5.4), (-102.0, 5.4)],
              W.D["floor"] + 0.8, SH.shade(floor, 1.12), ink=None)
    for i, y in enumerate((0.7, 3.0, 5.6)):
        cel.band(f"floor-board-{i}", [(-260, y), (260, y)], [(-260, y + 1.1), (260, y + 1.1)],
                 W.D["floor"] + 0.4 + 0.01 * i, SH.shade(floor, 0.88 + 0.03 * i))


def stool(cel):
    top = W.SEAT_H
    wood = P.WOOD[1]
    line = ink_of(wood)
    # the seat's top face: a narrow band, so the plane she rests on is visible
    cel.piece("stool-seat-top", [(2.6, top + 0.8), (19.4, top + 0.8), (19.4, top - 0.4),
                                 (2.6, top - 0.4)], W.D["stool_seat"] + 0.4,
              SH.shade(wood, 1.14), ink=line)
    cel.piece("stool-seat", [(2.0, top), (20.0, top), (20.0, top - 3.8), (2.0, top - 3.8)],
              W.D["stool_seat"], wood, shade=SH.shade(wood, 0.78), ink=line)
    cel.piece("stool-stretcher", [(5.0, 22.0), (18.4, 23.0), (18.4, 20.6), (5.0, 19.6)],
              W.D["stool_mid_leg"], SH.shade(wood, 0.94), ink=line)
    for name, x0, x1, d, tone in (("far", 16.0, 19.0, W.D["far_stool_leg"], 0.68),
                                  ("mid", 5.4, 8.0, W.D["stool_mid_leg"], 0.86),
                                  ("near", 16.6, 20.0, W.D["stool_near_leg"], 0.96)):
        cel.piece(f"stool-leg-{name}",
                  [(x0, top - 3.2), (x1, top - 3.2), (x1 - 0.4, 1.0), (x0 - 0.4, 1.0)],
                  d, SH.shade(wood, tone), ink=line)
    cel.piece("shadow-stool", blob((11.4, 1.1), 11.0, 1.7, 24), W.D["floor"] + 1.0,
              SH.shade(P.SHADOW[1], 0.86), ink=None)


def machine(cel):
    """Stand, bed, arm, head, handwheel, needle, pedal: one machine, seven pieces."""
    iron, wood = P.IRON[1], P.WOOD[1]
    iron_line, wood_line = ink_of(iron), ink_of(wood)
    y = W.BED_Y
    cel.piece("machine-stand", [(W.COL_X0 + 0.4, y - 3.0), (W.COL_X1 - 0.4, y - 3.0),
                                (W.COL_X1 - 1.0, 2.4), (W.COL_X0 + 1.0, 2.4)],
              W.D["machine_stand"], iron, shade=SH.shade(iron, 0.72), ink=iron_line)
    cel.piece("machine-foot", [(W.COL_X0 - 1.6, 2.8), (W.COL_X1 + 1.6, 2.8),
                               (W.COL_X1 + 2.2, 0.2), (W.COL_X0 - 2.2, 0.2)],
              W.D["machine_stand"] + 0.3, SH.shade(iron, 0.9), ink=iron_line)
    cel.piece("shadow-machine", blob(((W.COL_X0 + W.COL_X1) / 2, 1.0), 7.2, 1.4, 22),
              W.D["floor"] + 1.2, SH.shade(P.SHADOW[1], 0.88), ink=None)
    # bed: a wooden top; its edge is a dark band under a lit surface
    cel.piece("machine-bed", [(W.BED_X0, y + 0.9), (W.HEAD_X1, y + 0.9),
                              (W.HEAD_X1, y - 3.4), (W.BED_X0 + 0.8, y - 3.4)],
              W.D["machine_bed"], SH.shade(wood, 1.06), shade=SH.shade(wood, 0.84),
              ink=wood_line)
    # The one shape that says sewing machine: a horizontal arm over the bed, standing on a column
    # at the far end, with the head hanging over the needle at the near end.
    # One arm, one column, one head — and they must touch: a 2 cm gap between two dark pieces at
    # this size reads as a frame around a hole, not as a machine. The arm's ends are the column's
    # own x-range, so the join cannot come apart when either number moves.
    cel.piece("machine-arm", [(W.HEAD_X0 - 0.2, y + 17.8), (W.COL_X0 - 0.6, y + 20.0),
                              (W.COL_X1 + 0.9, y + 20.0), (W.COL_X1 + 0.9, y + 14.6),
                              (W.HEAD_X0 + 0.6, y + 13.2)],
              W.D["machine_arm"], iron, shade=SH.shade(iron, 0.74),
              light_cell=SH.shade(iron, 1.22), ink=iron_line)
    cel.piece("machine-column", [(W.COL_X0, y + 1.0), (W.COL_X1, y + 1.0),
                                 (W.COL_X1, y + 19.2), (W.COL_X0, y + 19.2)],
              W.D["machine_arm"] - 0.4, SH.shade(iron, 0.86),
              light_cell=SH.shade(iron, 1.12), ink=iron_line)
    # head: the block that holds the needle, hanging from the arm's near end over the bed
    cel.piece("machine-head", [(W.HEAD_X0 - 0.2, y + 17.8), (W.HEAD_X1 + 0.6, y + 17.8),
                               (W.HEAD_X1 + 0.6, y + 1.0), (W.HEAD_X0 - 0.2, y + 1.0)],
              W.D["machine_arm"] + 0.5, SH.shade(iron, 0.68),
              light_cell=SH.shade(iron, 1.02), ink=iron_line)
    cx, cy = W.WHEEL_C
    r = W.WHEEL_R
    cel.piece("wheel", blob((cx, cy), r, r, 30), W.D["wheel"], SH.shade(iron, 0.58), ink=iron_line)
    cel.band("wheel-rim", arc(cx, cy, r, r, 0, 360, 30), arc(cx, cy, r * 0.86, r * 0.86, 0, 360, 30),
             W.D["wheel"] + 0.8, SH.shade(iron, 1.30))
    for k in range(3):
        a = math.radians(30 + 120 * k)
        cel.piece(f"wheel-spoke-{k}",
                  [(cx + 2.2 * math.cos(a + 1.57), cy + 2.2 * math.sin(a + 1.57)),
                   (cx + r * 0.82 * math.cos(a + 0.10), cy + r * 0.82 * math.sin(a + 0.10)),
                   (cx + r * 0.82 * math.cos(a - 0.10), cy + r * 0.82 * math.sin(a - 0.10)),
                   (cx + 2.2 * math.cos(a - 1.57), cy + 2.2 * math.sin(a - 1.57))],
                  W.D["wheel"] + 0.5, SH.shade(iron, 1.15))
    cel.piece("wheel-hub", blob((cx, cy), 2.2, 2.2, 14), W.D["wheel"] + 1.2, P.BRASS[1],
              ink=ink_of(P.BRASS[1]))
    cel.piece("crank-knob", blob((cx + r * 0.62, cy - r * 0.62), 1.5, 1.5, 12),
              W.D["wheel"] + 1.6, SH.shade(wood, 1.10), ink=wood_line)
    # pedal: the far foot's support, a flat plate on a short post
    # pedal: a flat iron plate on a post, placed under the far shoe by the same number the shoe
    # uses, so the foot stands on it instead of near it
    lo, hi = min(W.HEEL_FAR[0], W.TOE_FAR[0]) - 0.6, max(W.HEEL_FAR[0], W.TOE_FAR[0]) + 0.6
    post_x = 0.5 * (lo + hi)
    cel.piece("pedal-post", [(post_x - 0.8, W.FAR_SOLE), (post_x + 0.8, W.FAR_SOLE),
                             (post_x + 0.5, 1.0), (post_x - 1.1, 1.0)],
              W.D["plate"], SH.shade(iron, 0.9), ink=iron_line)
    cel.piece("pedal", [(lo, W.FAR_SOLE), (hi, W.FAR_SOLE),
                        (hi + 0.4, W.FAR_SOLE - 1.5), (lo - 0.4, W.FAR_SOLE - 1.5)],
              W.D["plate"] + 0.4, SH.shade(iron, 1.12), ink=iron_line)
    cel.piece("shadow-pedal", blob((post_x, 1.0), 5.0, 1.1, 20), W.D["floor"] + 1.4,
              SH.shade(P.SHADOW[1], 0.84), ink=None)
    # the work: cloth on the bed, running out under the presser foot
    cloth = P.SHIRT[1]
    cel.piece("work-cloth", [(W.BED_X0 - 0.4, y + 1.5), (W.HEAD_X1 - 1.0, y + 1.3),
                             (W.HEAD_X1 - 1.0, y + 0.2), (W.BED_X0 - 0.2, y + 0.4)],
              W.D["cloth"], SH.shade(cloth, 1.08), shade=SH.shade(cloth, 0.90),
              ink=ink_of(cloth))
    cel.band("seam-line", [(W.BED_X0 + 1.0, y + 0.85), (W.NEEDLE_X + 2.0, y + 0.75)],
             [(W.BED_X0 + 1.0, y + 0.55), (W.NEEDLE_X + 2.0, y + 0.45)],
             W.D["cloth"] + 0.5, P.SEAM[1])
