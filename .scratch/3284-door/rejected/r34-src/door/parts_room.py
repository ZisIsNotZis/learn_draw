"""The room, the doorway, the open leaf, the wet floor. Floors and walls are flat-depth planes;
the leaf, the jamb and the threshold are pieces."""
import numpy as np

from . import swatch as P
from . import world as W
from .cel import blob, sharp, smooth
from .figure import ink, shade

X0, X1 = -170.0, 115.0
TOP = 212.0
FLOOR_TOP = 0.2            # where the wall ends and the floor begins; both figures stand above it


def room(cel):
    # the wet outside seen through the opening: the brightest field in the picture
    cel.flat("outside", [(W.OPEN_X0 - 60.0, -6.0), (W.OPEN_X0 + 60.0, -6.0),
                         (W.OPEN_X0 + 60.0, TOP), (W.OPEN_X0 - 60.0, TOP)],
             W.D["outside"], P.OUTSIDE)
    cel.flat("outside-kerb", [(W.OPEN_X0 - 10.0, -6.0), (W.OPEN_X0 + 30.0, -6.0),
                              (W.OPEN_X0 + 30.0, 26.0), (W.OPEN_X0 - 10.0, 22.0)],
             W.D["outside"] + 0.5, P.OUTSIDE_GROUND)
    # the rain: three thin bands at different depths, so the engine can put one behind B's arm and
    # one in front of it. Angle follows the still air after the shower.
    for i, (ax, ay) in enumerate(((-165.0, 196.0), (-150.0, 202.0), (-126.0, 190.0),
                                  (-118.0, 196.0), (-143.0, 186.0), (-160.0, 171.0))):
        cel.piece(f"rain-{i}", [(ax, ay), (ax + 2.2, ay - 0.4), (ax + 1.2, ay - 9.0),
                                (ax + 0.6, ay - 9.0)], W.D["rain"] + 2.0 * i, P.RAIN, ink=None)
    # the wall, split round the opening by construction: two flat pieces. R24: the wall used to run
    # down to y=-6, i.e. past the floor's top edge at 0.2, and it sits NEARER the reader than the
    # floor. So on A's side of the opening there was no floor at all: A's boots stood on
    # wall-coloured ground while B's stood on the bright spill, and a cold viewer said the doorway
    # "looks like two pictures pasted together". A wall stops where the floor starts.
    cel.flat("wall-left", [(X0, FLOOR_TOP), (W.OPEN_X0 - W.REVEAL, FLOOR_TOP),
                           (W.OPEN_X0 - W.REVEAL, TOP), (X0, TOP)], W.D["wall"], P.WALL)
    cel.flat("wall-right", [(W.OPEN_X1, FLOOR_TOP), (X1, FLOOR_TOP), (X1, TOP),
                            (W.OPEN_X1, TOP)], W.D["wall"], P.WALL)
    cel.flat("wall-head", [(W.OPEN_X0 - W.REVEAL, W.OPEN_HEAD), (W.OPEN_X1, W.OPEN_HEAD),
                           (W.OPEN_X1, TOP), (W.OPEN_X0 - W.REVEAL, TOP)],
             W.D["wall"], P.WALL)
    # the little light there is falls from outside: the wall near the opening is lighter
    # the wall right of the opening is only a shade lighter than the rest: at 1.35 it read as a
    # second pier standing beside the door (build E), which is the failure this replaces
    cel.flat("wall-catch", [(W.OPEN_X1, 6.0), (W.OPEN_X1 + 9.0, 7.0),
                            (W.OPEN_X1 + 9.0, W.OPEN_HEAD), (W.OPEN_X1, W.OPEN_HEAD)],
             W.D["wall"] + 0.3, shade(P.WALL, 1.16))
    cel.flat("wall-shadow-l", [(W.OPEN_X0 - W.REVEAL, 8.0), (W.OPEN_X0 - W.REVEAL - 14.0, 10.0),
                               (W.OPEN_X0 - W.REVEAL - 14.0, W.OPEN_HEAD),
                               (W.OPEN_X0 - W.REVEAL, W.OPEN_HEAD)],
             W.D["wall"] + 0.3, P.WALL_SHADE)
    cel.flat("floor", [(X0, -8.0), (X1, -8.0), (X1, FLOOR_TOP), (X0, FLOOR_TOP)],
             W.D["floor"], P.FLOOR)
    for i, y in enumerate((FLOOR_TOP - 1.6, FLOOR_TOP - 3.8, FLOOR_TOP - 6.0)):
        cel.flat(f"board-{i}", [(X0, y), (X1, y), (X1, y + 0.55), (X0, y + 0.55)],
                 W.D["floor"] + 0.5 + 0.01 * i, shade(P.FLOOR, 1.14 - 0.06 * i))


def doorway(cel):
    # the reveal: the opening's left inner face, seen at an angle — the one surface that says
    # "this is a hole in a wall" rather than a bright rectangle drawn on it
    cel.flat("reveal", [(W.OPEN_X0 - W.REVEAL, -6.0), (W.OPEN_X0, -6.0), (W.OPEN_X0, W.OPEN_HEAD),
                        (W.OPEN_X0 - W.REVEAL, W.OPEN_HEAD)], W.D["reveal"], P.JAMB)
    cel.flat("reveal-lit", [(W.OPEN_X0 - W.REVEAL, -6.0), (W.OPEN_X0 - W.REVEAL + 2.0, -6.0),
                            (W.OPEN_X0 - W.REVEAL + 2.0, W.OPEN_HEAD),
                            (W.OPEN_X0 - W.REVEAL, W.OPEN_HEAD)], W.D["reveal"] + 0.4,
             shade(P.JAMB, 1.6))
    # the threshold plate across the opening: a stepped bar, the one thing under both people.
    # R24: it sat at depth -6.0, exactly B's near boot's depth (-6.0), so the bar and the boot were
    # a tie and the bar was drawn ACROSS the sole — a cold viewer read the near shoe as "passing
    # through the threshold". The plate is a step lying in the opening, behind the boot that has
    # already crossed it, so the sole rests on the lip instead of cutting it.
    cel.piece("threshold", sharp([(W.OPEN_X0 - W.REVEAL, W.THRESH_Y), (W.OPEN_X1, W.THRESH_Y),
                                  (W.OPEN_X1, 0.0), (W.OPEN_X0 - W.REVEAL, 0.0)]),
              W.D["threshold"] - 1.4, P.THRESH, ink=ink(P.THRESH))
    cel.piece("threshold-lip", sharp([(W.OPEN_X0 - W.REVEAL, W.THRESH_Y + 0.9),
                                      (W.OPEN_X1, W.THRESH_Y + 0.9),
                                      (W.OPEN_X1, W.THRESH_Y - 0.2),
                                      (W.OPEN_X0 - W.REVEAL, W.THRESH_Y - 0.2)]),
              W.D["threshold"] - 1.1, shade(P.THRESH, 1.3), ink=None)
    # the leaf, swung open into the room. R23: this used to be a 5.6 cm vertical strip — a door
    # seen exactly edge-on, which at 3.6 px/cm is 20 px of line and no door at all. A reader could
    # not see a leaf, so a hand on it could not be seen holding it. The leaf is now a plane:
    # hinged on the opening's right jamb, swung toward the viewer, its free edge 15 cm into the
    # room and drawn as a foreshortened quad (the free edge reads shorter and lower than the
    # hinged one, which is what gives the swing its diagonal). Everything on it is placed in
    # leaf coordinates (u hinge→free, v bottom→top) so the panels keep the plane's perspective.
    quad = [(W.LEAF_X0, 0.8), (W.LEAF_X1, 2.2), (W.LEAF_X1, W.LEAF_TOP_FREE),
            (W.LEAF_X0, W.LEAF_TOP_HINGE)]

    def lp(u, v):
        """a point on the leaf's face: u=0 at the hinge, u=1 at the free edge."""
        xh, yh0, xf, yf0 = W.LEAF_X0, 0.8, W.LEAF_X1, 2.2
        h = W.LEAF_TOP_HINGE
        top = h + (W.LEAF_TOP_FREE - h) * u
        bot = yh0 + (yf0 - yh0) * u
        return (xh + (xf - xh) * u, bot + (top - bot) * v)

    cel.piece("leaf", sharp([lp(0.0, 0.0), lp(1.0, 0.0), lp(1.0, 1.0), lp(0.0, 1.0)]),
              W.D["leaf"], P.LEAF, ink=ink(P.JAMB))
    # four panels, inset in leaf space: two tall above the lock rail, two short below
    for i, (u0, u1, v0, v1) in enumerate(((0.10, 0.46, 0.50, 0.93), (0.54, 0.90, 0.50, 0.93),
                                          (0.10, 0.46, 0.07, 0.43), (0.54, 0.90, 0.07, 0.43))):
        cel.piece(f"leaf-panel-{i}", sharp([lp(u0, v0), lp(u1, v0), lp(u1, v1), lp(u0, v1)]),
                  W.D["leaf"] + 0.4, shade(P.LEAF, 0.62), ink=None)
    # the free edge turns into the room's dim light: a bright strip on it, which is the line that
    # separates the door from the dark wall it is swung against
    cel.piece("leaf-edge", sharp([lp(0.955, 0.0), lp(1.0, 0.0), lp(1.0, 1.0), lp(0.955, 1.0)]),
              W.D["leaf"] + 0.6, shade(P.LEAF, 2.5), ink=None)
    # two butt hinges on the hinged edge: the one detail that says the leaf is attached to the
    # doorway and swings, rather than being a green board standing in the room
    # R33: the hinges used to be brass, i.e. the same yellow as the knob, 24 cm apart on the same
    # leaf. A cold reader put it exactly: two brass fittings that cannot both be true. They are the
    # leaf's own iron now — visible as a change of value on the stile, not as a second handle.
    for i, hv in enumerate((0.24, 0.70)):
        cel.piece(f"leaf-hinge-{i}", sharp([lp(0.0, hv), lp(0.03, hv),
                                            lp(0.03, hv + 0.05), lp(0.0, hv + 0.05)]),
                  W.D["leaf"] + 0.8, shade(P.LEAF, 1.9), ink=None)
    # R28: the knob was missing. R25 rewrote this block to place it from world.KNOB_Y and left the
    # comment without the piece, so the hand closed on a bare edge while build-report.json went on
    # reporting a_knob_x_cm -92.9. A report that measures an object the renderer never draws is
    # worse than no measurement: it is the check's own blind spot.
    cel.piece("knob", smooth(blob((W.KNOB_X, W.KNOB_Y), W.KNOB_RX, W.KNOB_RY, 14), 2),
              W.D["knob"], P.BRASS, ink=ink(P.BRASS))
    # the knob on the free stile, where A's hand closes on it. R25: this used to be a hardcoded
    # (-89.0, 95.0) — a literal that ignored world.KNOB_Y and sat 24 px BELOW A's fingertips, so the
def wet_floor(cel):
    """The after-rain part, in the only band it has pixels for.

    R26: everything this function used to draw above y=0.2 was painted on the wall — the room's
    boards are the bottom 20 px of the paper (FLOOR_TOP = 0.2 cm), so a "spill on the boards" at
    y 0.5..22 was an upright pale patch behind the figures' legs, and four cold readers in a row
    called it a doormat. What is left here is what actually fits: the shadows lying on the boards,
    and water standing in them. The reflection of the opening is drawn THROUGH the door on the
    outside ground (see room()), which is the only surface in this picture with room to show it.
    """
    # A's shadow reaches back toward the door: who gives way is partly said by whose shadow lies
    # where
    cel.flat("a-shadow", [(-66.0, 1.0), (-42.0, 1.2), (-36.0, 19.0), (-76.0, 17.0)],
             W.D["floor_sheen"] + 2.0, shade(P.FLOOR, 0.62))
    # R24: this began at y=0.6, i.e. inside the threshold plate's band (0..1.6) and NEARER than it,
    # so the shadow was painted over the plate and hung below it as a dark tongue through the only
    # continuous line in the picture. B's shadow lies on the boards in the room, which means it
    # starts on the room side of the plate.
    cel.flat("b-shadow", [(-146.0, -0.3), (-122.0, -0.1), (-119.0, 7.6), (-150.0, 6.6)],
             W.D["floor_sheen"] + 1.6, shade(P.FLOOR, 0.7))
    # three puddles A's feet stand clear of. R26: they were at y 2.6..4.0 cm — above the boards,
    # i.e. floating on the wall as pale lozenges. They are now flat in the board band, and dark
    # rims rather than pale fills: water on a dark floor is a darker hole with a bright lip, and
    # at this scale a pale blob reads as a dropped object.
    for i, (cx, rx, ry) in enumerate(((-112.0, 5.6, 0.62), (-52.0, 7.0, 0.68),
                                      (-86.0, 3.8, 0.50))):
        cel.piece(f"puddle-{i}", smooth(blob((cx, -3.3), rx, ry, 18), 2),
                  W.D["floor"] + 1.0 + 0.1 * i, P.PUDDLE, ink=None)
    # R27: the doorway's light lands on the boards. The opening is the only light source in the
    # picture and the floor beside it was a flat dark band, so the space between the two figures was
    # wall-coloured and nobody's way was a shape. Three nested quads, brightest at the opening's
    # room edge and fading to a point short of A's boots, so the boots stand ON the light.
    for i, x1 in enumerate((-17.0, -36.0, -55.0)):
        cel.flat(f"door-spill-{i}", [(W.OPEN_X1 + 0.4, -0.6), (x1, -0.6),
                                     (x1, 1.5 - 0.45 * i), (W.OPEN_X1 + 0.4, 1.5)],
                 W.D["floor"] + 1.2 + 0.01 * i, shade(P.FLOOR_LIGHT, 0.62 + 0.20 * i))
    # R28: the doorway's light rakes onto the room wall, and the band it makes is the empty space
    # A has left for B. The wall right of the opening used to be one flat dark value, so the only
    # light in the picture was inside the opening — which B fills — and "someone made room" had no
    # ground to be given on. Two nested bands, brightest at the jamb, top edge falling as it runs
    # into the room, stopping at A's coat: a lit strip with a person standing outside it.
    for i, (xf, yf, k) in enumerate(((-76.0, 150.0, 1.34), (-86.0, 168.0, 1.62))):
        cel.flat(f"wall-rake-{i}", [(W.OPEN_X1, FLOOR_TOP), (xf, FLOOR_TOP),
                                    (xf, yf), (W.OPEN_X1, W.OPEN_HEAD)],
                 W.D["wall"] + 0.4 + 0.01 * i, shade(P.WALL, k))
    # the boards' own wet sheen: three short bright rungs lying IN the board band, between the
    # boards rather than on the wall. This is the whole difference between "wet floor" and "mat".
    for i, (x0, x1, y) in enumerate(((-150.0, -104.0, -1.4), (-146.0, -112.0, -4.2),
                                     (-140.0, -122.0, -6.4))):
        cel.flat(f"board-sheen-{i}", [(x0, y), (x1, y), (x1, y + 0.5), (x0, y + 0.5)],
                 W.D["floor"] + 1.5 + 0.01 * i, shade(P.FLOOR_LIGHT, 1.35))


def lamp(cel):
    """A wall lamp at the room's end. Without a second light the two figures' shadows cannot
    disagree, and two shadows leaving the bodies in different directions is what says the
    outside light is the key for one of them and not the other."""
    if not W.LAMP_ON:
        return
    lx, ly = W.LAMP
    cel.piece("lamp-arm", sharp([(lx - 9.0, ly), (lx - 0.6, ly), (lx - 0.6, ly - 0.9),
                                 (lx - 9.0, ly - 0.9)]), W.D["wall_lamp"] + 1.0,
              shade(P.JAMB, 1.5), ink=None)
    cel.piece("lamp-shade", sharp([(lx - 3.4, ly - 0.6), (lx + 3.4, ly - 0.6),
                                   (lx + 2.2, ly - 3.4), (lx - 2.2, ly - 3.4)]),
              W.D["wall_lamp"] + 1.2, shade(P.WATER, 0.9), ink=None)
