"""The stairwell: the ground, the wall with its window, and the flight.

Three decisions here, each one taken because the previous build of this frame failed on it:

1. **The wall is four rectangles, not one.** A rectangle cannot have a hole in it, so the wall is
   split above / below / left / right of the window. The first build drew one wall plane and a
   window on top; the pale ground behind the wall then showed through the gap the window's own
   band left, and the frame grew a pale horizontal stripe across its middle that read as sky.
   (`#3284`'s FRICTION names this as the doorway problem; here it is the same problem, caught in
   the second look rather than the fourth build.)

2. **The flight is one stepped silhouette.** Four independent tread bands floating over a wall read
   as four boxes. A flight reads because its *edge* is a staircase: one polygon that steps down,
   with a lit strip along each tread's top and a dark undercut beneath each nosing.

3. **The ground runs under everything.** The street is a narrow bright band at the foot of the
   wall, full width, so the bottom of the picture has a floor instead of a void — the doorway frame
   left a fifth of its paper empty below the boards, and that emptiness is what made its floor look
   like two pasted pictures.

Values, in the order the eye must find them: load (lightest) > street > tread tops > wall > stair
faces > window pane. Nothing on the wall is within 10% of the mattress's value.
"""
import math

from . import swatch as P
from . import world as W
from .cel import sharp
from .figure import shade

LEFT, RIGHT = -118.0, 130.0
GROUND = W.STREET_Y - 10.0        # the paper's foot: world 26 cm


def ground(cel):
    """The street: a bright band at the foot of the wall, and the kerb's dark lip below it."""
    cel.flat("street", [(LEFT, W.STREET_Y), (RIGHT, W.STREET_Y), (RIGHT, GROUND + 3.0),
                        (LEFT, GROUND + 3.0)], W.D["street"], P.FLAGSTONE)
    cel.flat("kerb", [(LEFT, GROUND + 3.0), (RIGHT, GROUND + 3.0), (RIGHT, GROUND),
                      (LEFT, GROUND)], W.D["kerb"], P.KERB)


def wall(cel):
    """The wall, split round the window: above, below, left, right. Four flats, one value."""
    x0, x1, y0, y1 = W.WIN["x0"], W.WIN["x1"], W.WIN["y0"], W.WIN["y1"]
    cel.flat("wall-above", [(LEFT, y1), (RIGHT, y1), (RIGHT, W.WALL_TOP), (LEFT, W.WALL_TOP)],
             W.D["wall"], P.WALL)
    cel.flat("wall-below", [(LEFT, W.STREET_Y - 1.0), (RIGHT, W.STREET_Y - 1.0), (RIGHT, y0),
                            (LEFT, y0)], W.D["wall"], P.WALL)
    cel.flat("wall-left", [(LEFT, y0), (x0, y0), (x0, y1), (LEFT, y1)], W.D["wall"], P.WALL)
    cel.flat("wall-right", [(x1, y0), (RIGHT, y0), (RIGHT, y1), (x1, y1)], W.D["wall"], P.WALL)
    # the window: dark glass, thin frame, light sill. Dark on purpose — a lit pane here is the
    # second pale mass that would fight the load.
    cel.piece("window", sharp([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]),
              W.D["window"], P.WINDOW, ink=shade(P.WINDOW, 0.7))
    mid = (x0 + x1) / 2.0
    cel.piece("window-bar-v", sharp([(mid - 1.2, y0), (mid + 1.2, y0), (mid + 1.2, y1),
                                     (mid - 1.2, y1)]), W.D["window_bar"], P.WALL_DARK, ink=None)
    cel.piece("window-bar-h", sharp([(x0, y1 - 2.4), (x1, y1 - 2.4), (x1, y1 - 0.8),
                                     (x0, y1 - 0.8)]), W.D["window_bar"], P.WALL_DARK, ink=None)
    # R25 (r13): 1.55 -> 1.16, and this one has a blind reader's coordinates on it. At 1.55 the sill
    # rendered #b6b8b6 (182,184,181) as a 146 x 7 px bar at paper x 104-250, y 283-290 -- i.e.
    # directly under A's fist, which is at y 246-275. Two independent cold readers of r11 named that
    # exact rectangle as the thing that breaks the picture ("a pale-grey rect x104-108 y259-268" and
    # "cool grey strip b6b8b6 x105-140 y283-289, a hue used nowhere else"). It is the frame's second
    # brightest value, 2 units off the load's own side face (#b4ae9e), sitting under the one hand the
    # picture most needs read as holding -- a second pale mass fighting the load, which is the exact
    # failure this file's own window spill already guards against ("the ceiling on this is 1.13").
    # The sill had no such ceiling and was 3x past it. 1.16 puts it one step up from the wall
    # (#777b76), continuous with the spill beneath it, so it still says "ledge, not hole" without
    # competing with the load. Its geometry is unchanged; only its value moves.
    cel.piece("window-sill", sharp([(x0 - 2.2, y0 - 2.6), (x1 + 2.2, y0 - 2.6),
                                    (x1 + 2.2, y0), (x0 - 2.2, y0)]),
              W.D["sill"], shade(P.WALL, 1.16), ink=None)
    # the spill under the sill: two bands, the outer 7% up on the wall. 16% was what read as a
    # second object beside the door in #3284, so the ceiling on this is 1.13.
    for i, (k, drop) in enumerate(((1.07, 30.0), (1.13, 14.0))):
        cel.flat(f"window-spill-{i}", [(x0, y0), (x1, y0), (x1 + 1.6, y0 - drop),
                                       (x0 - 1.6, y0 - drop)],
                 W.D["spill"] + 0.01 * i, shade(P.WALL, k))
    # the handrail: a board on the wall, parallel to the flight, its top edge catching the light
    r0 = (W.LANDING_X1, W.LANDING_Y + W.RAIL_RISE)
    r1 = (W.BOTTOM_X, W.STREET_Y + W.RAIL_RISE)
    cel.piece("rail", sharp([r0, r1, (r1[0], r1[1] - 6.0), (r0[0], r0[1] - 6.0)]),
              W.D["rail"], P.RAIL, ink=shade(P.RAIL, 0.55))
    # R18 (r7): `ink=None` on this piece meant the rail's TOP EDGE was drawn as nothing at all, so
    # the bright strip that catches the light on a handrail read as a gap of background between the
    # rail and the wall (measured on r6 at x=299: the run there was #3c3a36, i.e. the background,
    # not the lit rail). The owner's brief named this bug directly. A lit edge on a dark rail needs
    # its own ink or it is a hole in the picture.
    cel.piece("rail-top", sharp([(r0[0], r0[1] + 1.4), (r1[0], r1[1] + 1.4),
                                 (r1[0], r1[1]), (r0[0], r0[1])]),
              W.D["rail_top"], shade(P.RAIL, 1.50), ink=shade(P.RAIL, 0.55))
    # posts, one per riser: the rail's height repeated, which is what makes it read as a rail
    for i, (sx0, _sx1, sy) in enumerate(W.STEPS):
        px = sx0 + 1.6
        cel.piece(f"rail-post-{i}", sharp([(px, sy), (px + 3.0, sy), (px + 3.0,
                                                                     sy + W.RAIL_RISE + 1.2),
                                           (px, sy + W.RAIL_RISE + 1.2)]),
                  W.D["rail_post"] - 0.1 * i, P.RAIL, ink=shade(P.RAIL, 0.55))
    # R17: the rail's lower end stopped in mid-air. `rail` runs from the landing's edge to
    # BOTTOM_X, and the three posts stand one per riser INSIDE that span, so the last 26 cm of rail
    # had nothing under it and ended as a grey flap beside B's hip (measured on r5 at paper
    # ~(390, 455), no post within 40 px). A rail ends on a newel: one post at the flight's bottom
    # edge, standing on the lowest tread, with the rail landing on its top. This is the piece that
    # ends the handrail instead of letting it fray out of the picture.
    # R18 (r7): placed at BOTTOM_X + 1.5, not -1.5. Measured on r6: the newel at 32.5 cm sits at
    # paper x ~= 386, and B's boots and legs occupy 354-380 there, so his own body hid the one post
    # that was supposed to end the rail. A newel is outside the flight it terminates; +1.5 cm puts
    # it at 388-400, clear of his shin and on the reader's side of him.
    nx = W.BOTTOM_X + 1.5
    ny = W.STEPS[-1][2]
    # R28 (r15): the newel's top comes down 8 cm. A blind read of r14 measured the load's underside
    # passing 1-3 px above the pale cap at x 404-434, and read the consequence correctly: "the slab,
    # not the person, seems to rest on the post there". Nothing was intended to touch there -- the
    # newel's job is to end the handrail (R17), not to hold the load -- but at that height the picture
    # offered a second, wrong support under a hand that is the real one. Eight cm clears the cap from
    # the load entirely (measured: no cap tone left in the load's columns) while the post still lands
    # under the rail's own end, which is the only job it has to do.
    CAP_DROP = 8.0
    cel.piece("rail-newel", sharp([(nx, ny), (nx + 4.4, ny),
                                   (nx + 4.4, ny + W.RAIL_RISE + 2.0 - CAP_DROP),
                                   (nx, ny + W.RAIL_RISE + 2.0 - CAP_DROP)]),
              W.D["rail_post"] + 0.1, P.RAIL, ink=shade(P.RAIL, 0.55))
    cel.piece("rail-newel-cap", sharp([(nx - 1.2, ny + W.RAIL_RISE + 2.0 - CAP_DROP),
                                      (nx + 5.6, ny + W.RAIL_RISE + 2.0 - CAP_DROP),
                                      (nx + 5.6, ny + W.RAIL_RISE + 3.4 - CAP_DROP),
                                      (nx - 1.2, ny + W.RAIL_RISE + 3.4 - CAP_DROP)]),
              W.D["rail_post"] + 0.15, shade(P.RAIL, 1.55), ink=shade(P.RAIL, 0.55))


def contact(cel):
    """The shadow each carrier throws onto the surface he stands on.

    WHY THIS IS THE WEIGHT CUE THAT WAS MISSING. Five blind readers across r10f and a1 named the
    same absence in their own words: "no cast shadow under the feet", "neither figure casts to
    ground", "zero cast shadows on the floor". r10 added ONE shadow, the load's, onto the wall --
    and both readers of r10 who reported a heavy read credited it as the only mass cue in the
    frame. A body holding half a mattress presses on the step it stands on, and that press is the
    one piece of weight evidence a 640x700 frame can show at 1:1 without inventing detail.

    Geometry, not taste: an ellipse under each pair of boots, drawn on the tread's lit top, its
    centre under the boot's own ankle and its width 1.7 x the boot's own length. A shadow that is
    wider than the foot reads as a puddle; one narrower reads as a smudge. The value is the tread's
    own tone at 0.55, so it darkens the surface it belongs to rather than introducing a new grey.

    Depth: just in front of the tread's surface and well behind the boot that stands on it, so the
    boot draws over its own shadow and the shadow never floats across a leg.
    """
    # MEASURED, not chosen: the first cut used 0.55 on the tread's own tone, one 12 cm ellipse per
    # foot. At 5x it was a faint smudge; at 1:1 -- the size a reader actually sees -- it was not
    # visible at all, which is the same failure as r10's wall shadow at 0.90. So: 0.40 (the tread is
    # 7d786d, the shadow 32302c -- a clear step down and still a shade of stone, not a black hole),
    # 15 cm across, and 3.0 cm tall instead of 2.0, because a contact shadow seen from slightly above
    # is a flat spread, not a disc. It also spans BOTH boots of each figure now: one shadow per foot
    # left a pale gap between them that read as two separate objects touching the floor.
    for name, feet, depth in (
            ("a", (W.A_FOOT_FRONT, W.A_FOOT_BACK), W.D["tread"] - 0.05),
            ("b", (W.B_FOOT_FRONT, W.B_FOOT_BACK), W.D["tread"] + 0.05)):
        xs = [f[0] for f in feet]
        cx = 0.5 * (min(xs) + max(xs))
        half = 0.5 * (max(xs) - min(xs)) + 13.0
        fy = feet[0][1]
        pts = []
        for k in range(20):
            t = 2.0 * math.pi * k / 20
            pts.append((cx + half * math.cos(t), fy - 1.9 + 3.0 * math.sin(t)))
        cel.piece(f"{name}-contact", pts, depth, shade(P.STAIR_TREAD, 0.40), ink=None)


def flight(cel):
    """The flight as one stepped silhouette, then the lit top of every tread and the landing."""
    # the silhouette: down from the landing's edge, one tread and one riser at a time, to the street
    # the outline steps: down a riser at the landing's edge, right along the tread, down again —
    # four corners per step. Writing it as one point per step gives a diagonal ramp, which is what
    # build 3 drew and what a reader would call a slope, not a flight.
    pts = [(W.LANDING_X1, W.LANDING_Y)]
    for sx0, sx1, sy in W.STEPS:
        pts.append((sx0, sy))          # down the riser
        pts.append((sx1, sy))          # along the tread
    # R7: the block used to close at the paper's foot, so the flight's own mass covered the street
    # band and the frame's bottom third was one dark slab. A flight seen from the side STANDS on
    # the ground: its mass closes on the street line, and the street's own bright band stays visible
    # below it. That band is what tells the reader the stairs end somewhere.
    pts += [(W.BOTTOM_X, W.STREET_Y), (W.LANDING_X1, W.STREET_Y)]
    cel.flat("stair-block", pts, W.D["riser_face"], P.STAIR_RISER)
    # the tread tops: a lit parallelogram on each step, whose front edge is the nosing. This is the
    # line that makes a stair read, so it is the brightest thing on the stone.
    for i, (sx0, sx1, sy) in enumerate(W.STEPS):
        top = sy
        # R6: these were parallelograms, each one sliding 1.6 cm right as it rose, which is a
        # drawing of a slope. Seen from the side, a tread is a horizontal band and its nosing is a
        # horizontal line; the stair reads because those horizontals repeat at a fixed drop.
        cel.flat(f"tread-{i}", [(sx0, top), (sx1, top), (sx1, top + W.TREAD_BAND),
                                (sx0, top + W.TREAD_BAND)],
                 W.D["tread"] + 0.1 * i, P.STAIR_TREAD)
        # the nosing sits on the tread's FRONT edge, i.e. the surface line itself: it is the lip
        # the boot stands behind, so it is drawn at the bottom of the band and not at its top.
        cel.flat(f"nosing-{i}", [(sx0, top + 1.8), (sx1, top + 1.8),
                                 (sx1, top), (sx0, top)],
                 W.D["nosing"] + 0.1 * i, P.STAIR_EDGE)
        # the undercut shadow directly under each nosing: the dark that makes the step an edge and
        # not a change of paint
        cel.flat(f"undercut-{i}", [(sx0, top - 1.6), (sx1, top - 1.6), (sx1, top),
                                   (sx0, top)], W.D["riser_face"] + 0.5 + 0.1 * i,
                 shade(P.STAIR_RISER, 0.62))
    # R16: the landing's MASS. Until r5 the landing was a lit band with nothing drawn under it, so
    # x 0-186 was background from y 492 down to the street band at 681 — the left third of the frame
    # was empty and A stood on a slab hanging in air. `stair-block` already closed the flight down to
    # the street; the landing was simply never given the same treatment. Found by a cold reader, who
    # measured it as "no riser between A's landing and tread 1" and "B stands on a platform, not a
    # step". The fill is the riser face's own value, so it reads as the landing's side and not as a
    # new object; nothing above it changes.
    cel.flat("landing-block", [(W.LANDING_X0, W.LANDING_Y), (W.LANDING_X1, W.LANDING_Y),
                               (W.LANDING_X1, W.STREET_Y), (W.LANDING_X0, W.STREET_Y)],
             W.D["riser_face"] - 0.1, P.STAIR_RISER)
    # the landing: its own lit surface, level with the top step, running back to the left edge
    cel.flat("landing", [(W.LANDING_X0, W.LANDING_Y), (W.LANDING_X1, W.LANDING_Y),
                         (W.LANDING_X1, W.LANDING_Y + W.TREAD_BAND),
                         (W.LANDING_X0, W.LANDING_Y + W.TREAD_BAND)],
             W.D["tread"] - 0.1, P.STAIR_TREAD)
    cel.flat("landing-nosing", [(W.LANDING_X0, W.LANDING_Y + 1.8),
                                (W.LANDING_X1, W.LANDING_Y + 1.8),
                                (W.LANDING_X1, W.LANDING_Y),
                                (W.LANDING_X0, W.LANDING_Y)],
             W.D["nosing"] - 0.1, P.STAIR_EDGE)
