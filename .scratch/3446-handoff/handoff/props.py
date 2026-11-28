"""The set: floor, wall, rack of timber, the beam, the trestle, and the beam's shadow.

Each piece answers one of the frame's three questions or stays out of the way of the two others:

  * the RACK's four lines all end on one vertical face (`RACK_FRONT_X`), so the beam's overhang is
    clear air against the wall — the empty space the handover happens in;
  * the BEAM is a box with three visible faces: the near face (lightest), the side band under it
    (its depth, one value down), and the far end's cut face (a third value). The published slice
    paid for this: a pale capsule with one stripe and no end face was read as a board, a door and a
    rolled rug, and its summary says the repair is "give it thickness";
  * each TRESTLE leg is a triangle (two legs, a rail between them) so it cannot be read as a
    person's leg, and its saddle sits on the beam's own axis, so "it will go there" is a line the
    picture already draws;
  * the beam's SHADOW on the wall is the beam's silhouette moved down and right, clear of it (the
    published slice measured that a shadow under the object is simply covered by the object).
"""
import math

from . import swatch as P
from . import world as W
from .cel import rect, sharp
from .figure import ink, shade


def room(cel):
    cel.flat("floor", [(W.WALL_X0 - 8.0, W.FLOOR_FRONT_Y), (W.WALL_X1 + 8.0, W.FLOOR_FRONT_Y),
                       (W.WALL_X1 + 8.0, W.FLOOR_Y), (W.WALL_X0 - 8.0, W.FLOOR_Y)],
             W.D["floor"], P.FLOOR)
    cel.flat("floor-front", [(W.WALL_X0 - 8.0, -40.0), (W.WALL_X1 + 8.0, -40.0),
                             (W.WALL_X1 + 8.0, W.FLOOR_FRONT_Y), (W.WALL_X0 - 8.0, W.FLOOR_FRONT_Y)],
             W.D["floor"] + 0.4, P.FLOOR_FRONT)
    cel.flat("wall", [(W.WALL_X0, W.FLOOR_Y), (W.WALL_X1, W.FLOOR_Y),
                      (W.WALL_X1, W.WALL_TOP), (W.WALL_X0, W.WALL_TOP)], W.D["wall"], P.WALL)


def rack(cel):
    """Four boards on two uprights; the boards' front ends all stop on `RACK_FRONT_X`.

    The boards are drawn as boxes with a lit top strip, and their FRONT ENDS are a separate piece
    at their own depth so the right-hand edge of the rack is a plane facing the camera and the beam's
    overhang has an edge to be measured against.
    """
    for i, y in enumerate(W.RACK_LINES):
        top, bot = y, y - W.RACK_BOARD_H
        cel.piece(f"rack-board-{i}", rect(W.WALL_X0, bot, W.RACK_FRONT_X, top),
                  W.D["rack"] - 0.2 * i, P.TIMBER, shade=shade(P.TIMBER, 1.12), ink=ink(P.TIMBER))
        cel.piece(f"rack-end-{i}", rect(W.RACK_FRONT_X - 3.0, bot, W.RACK_FRONT_X + 1.2, top),
                  W.D["rack"] - 0.2 * i - 0.5, P.TIMBER_END, ink=ink(P.TIMBER_END))
        # a shadow line under each board, on the wall: the rack is a stack of boards standing off a
        # wall, not a painted ladder.
        cel.piece(f"rack-under-{i}", rect(W.WALL_X0, bot - 4.5, W.RACK_FRONT_X - 2.0, bot - 1.0),
                  W.D["wall"] + 1.0, P.WALL_DARK, ink=None)
    for j, ux in enumerate((W.WALL_X0 + 4.0, W.RACK_FRONT_X - 26.0)):
        cel.piece(f"rack-upright-{j}", rect(ux, W.FLOOR_Y, ux + W.RACK_UPRIGHT_W, W.RACK_LINES[0]),
                  W.D["rack"] + 0.6, shade(P.TIMBER, 0.80), ink=ink(P.TIMBER))


def _beam_shape():
    """(spine, along-unit, down-unit) for the beam's axis, shared by face, band, end and shadow."""
    a, b = W.BEAM_LEFT, W.BEAM_RIGHT
    ang = math.radians(-W.BEAM_TIP_DEG)
    along = (math.cos(ang), math.sin(ang))
    down = (math.sin(ang), -math.cos(ang))
    n = 24
    # r29: THE SAG IS ON THE SPINE. `world.axis_y()` subtracts `sag_cm(x)` and `under_y`/`top_y`
    # build on it, so every number the ledger measures is the drawn curve. If the spine stayed
    # straight the drawing and the geometry would be two different beams 3.2 px apart at midspan -
    # exactly the class of bug that cost this slice fourteen revisions. The offset is vertical
    # (the beam is within 3.2 deg of level), so `down` is still the true thickness direction.
    spine = [(a[0] + along[0] * (W.BEAM_LEN * i / n),
              a[1] + along[1] * (W.BEAM_LEN * i / n) - W.sag_cm(a[0] + along[0] * (W.BEAM_LEN * i / n)))
             for i in range(n + 1)]
    return spine, along, down


def beam(cel):
    spine, along, down = _beam_shape()
    d = W.BEAM_HALF_DEPTH

    def at(p, k):
        """`k` cm down the face from the axis: positive is below the beam's centre line."""
        return (p[0] + down[0] * k, p[1] + down[1] * k)

    # the side band: the lower part of the depth, one value darker, inset at both ends so the near
    # face's own outline closes the silhouette (a band that runs past the end reads as a flap).
    band_pts = [at(p, d * 0.28) for p in spine] + [at(p, d) for p in reversed(spine)]
    pass  # r28e: the band is now drawn AFTER the face (see below), because at depth 26.0 the
    # face at 27.0 covered it completely and the beam had no visible thickness anywhere.
    # the far end's cut face: a quad at the right-hand end, tilted with the axis, a value down. It
    # is what makes the beam a solid and gives the overhang a visible termination.
    e0, e1 = at(spine[-1], d), at(spine[-1], -d)
    e2 = (e1[0] + along[0] * 7.0, e1[1] + along[1] * 7.0)
    e3 = (e0[0] + along[0] * 7.0, e0[1] + along[1] * 7.0)
    cel.piece("beam-end", sharp([e0, e1, e2, e3]), W.D["beam_end"], P.BEAM_END, ink=ink(P.BEAM_END))
    # the near face: the lightest field in the picture
    face = [at(p, -d) for p in spine] + [at(p, d) for p in reversed(spine)]
    cel.piece("beam-face", sharp(face), W.D["beam"], P.BEAM_LIGHT,
              shade=shade(P.BEAM_LIGHT, 0.93), ink=shade(P.BEAM_SIDE, 0.45))
    # one grain line along the face, inset from both ends and following the axis: a piece of timber
    # has grain, a board does not, and a straight line that crosses the fabric it is printed on was
    # one of the published slice's "this is a rigid panel" cues.
    line = ([at(p, -d * 0.30) for p in spine[3:-3]] +
            [at(p, -d * 0.18) for p in reversed(spine[3:-3])])
    cel.piece("beam-grain", sharp(line), W.D["beam_grain"], P.BEAM_LINE, ink=None)
    # r28e: THE BEAM'S VISIBLE THICKNESS. Drawn in front of the face, along its lower edge: without
    # it the beam is a flat cream field, and a hand at its lower edge has no edge to hook over -
    # measured, 0 px of P.BEAM_SIDE appeared anywhere in r28d.
    # r28f: TWO narrow edge planes, not a thick lower band. A 10-14 px dark band put every
    # fingertip on shade instead of on the cream, so the grip had nothing bright to break into
    # (measured: tips rise 6.6 px above the underside). A thin darker strip along the underside
    # (3.6 px) plus a lit plane along the top edge (5 px) make the beam a solid at 1:1 while
    # leaving the whole middle of the face cream for the hands to cross into.
    band2 = [at(p, d * 0.90) for p in spine] + [at(p, d) for p in reversed(spine)]
    cel.piece("beam-side", sharp(band2), 27.02, P.BEAM_SIDE,
              ink=ink(P.BEAM_SIDE))
    top2 = [at(p, -d) for p in spine] + [at(p, -d * 0.86) for p in reversed(spine)]
    cel.piece("beam-top", sharp(top2), 27.03, shade(P.BEAM_LIGHT, 1.10),
              ink=None)


def beam_shadow(cel):
    """The beam's shadow on the wall: its own silhouette moved down and right, clear of itself.

    Down and right because the frame's light is up-left (`cel.LIGHT_XY`), so every shade cell already
    falls that way; a shadow to the left would contradict every cell in the picture. The offset is
    large enough to clear the beam's own 76 px depth.
    """
    spine, _, down = _beam_shape()
    d = W.BEAM_HALF_DEPTH
    dx, dy = 10.0, -7.0

    def sh(p, k):
        return (p[0] + down[0] * k + dx, p[1] + down[1] * k + dy)
    pts = [sh(p, -d * 0.7) for p in spine] + [sh(p, d * 1.5) for p in reversed(spine)]
    cel.piece("beam-shadow", sharp(pts), W.D["wall"] + 0.8, shade(P.WALL, 0.78), ink=None)


def trestle(cel):
    """A-frames on a rail, each frame a closed triangle, the top the beam's own saddle line.

    Two frames (one near, one far) at different depths, so the trestle is a solid with a front and a
    back and cannot be read as a person's legs. The saddle's top is `TRESTLE_SADDLE_Y` - its own
    height, which `world.py` puts on the beam's axis.
    """
    cx = W.TRESTLE_X
    half = W.TRESTLE_LEG_SPREAD
    top = W.TRESTLE_SADDLE_Y - W.TRESTLE_SADDLE_H
    saddle_half = 13.0
    for tag, dx, depth, fill in (("trestle-far", 8.0, W.D["trestle_far"], shade(P.TRESTLE, 0.80)),
                                 ("trestle-near", 0.0, W.D["trestle"], P.TRESTLE)):
        a = (cx - half + dx, W.FLOOR_Y)
        b = (cx + half + dx, W.FLOOR_Y)
        apex = (cx + dx, top - 1.0)
        cel.piece(f"{tag}-frame", sharp([a, apex, b]), depth, fill, ink=ink(P.TRESTLE))
        cel.piece(f"{tag}-rail", rect(a[0] + 2.0, 17.0, b[0] - 2.0, 21.0), depth + 0.3,
                  shade(P.TRESTLE, 1.20), ink=None)
        cel.piece(f"{tag}-foot", rect(a[0] - 1.0, W.FLOOR_Y, a[0] + 4.0, W.FLOOR_Y + 1.6),
                  depth + 0.2, shade(P.TRESTLE, 1.25), ink=None)
        cel.piece(f"{tag}-foot2", rect(b[0] - 4.0, W.FLOOR_Y, b[0] + 1.0, W.FLOOR_Y + 1.6),
                  depth + 0.2, shade(P.TRESTLE, 1.25), ink=None)
    cel.piece("trestle-saddle", rect(cx - saddle_half, top - 1.2, cx + saddle_half, top + W.TRESTLE_SADDLE_H),
              W.D["trestle"] + 0.5, P.TRESTLE_SADDLE, shade=shade(P.TRESTLE_SADDLE, 1.18),
              ink=ink(P.TRESTLE))
    # the saddle's shadow on the floor: one soft patch, darker than the floor, so the trestle stands
    # on the floor instead of being pasted onto it.
    cel.piece("trestle-shadow", [(cx - half - 4.0, W.FLOOR_Y + 0.2), (cx + half + 4.0, W.FLOOR_Y + 0.2),
                                 (cx + half + 1.0, W.FLOOR_Y - 3.0), (cx - half - 6.0, W.FLOOR_Y - 3.0)],
              W.D["floor"] + 0.8, shade(P.FLOOR, 0.66), ink=None)
