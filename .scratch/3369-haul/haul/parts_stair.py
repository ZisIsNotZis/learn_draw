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
    cel.piece("window-sill", sharp([(x0 - 2.2, y0 - 2.6), (x1 + 2.2, y0 - 2.6),
                                    (x1 + 2.2, y0), (x0 - 2.2, y0)]),
              W.D["sill"], shade(P.WALL, 1.55), ink=None)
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
    cel.piece("rail-newel", sharp([(nx, ny), (nx + 4.4, ny), (nx + 4.4, ny + W.RAIL_RISE + 2.0),
                                   (nx, ny + W.RAIL_RISE + 2.0)]),
              W.D["rail_post"] + 0.1, P.RAIL, ink=shade(P.RAIL, 0.55))
    cel.piece("rail-newel-cap", sharp([(nx - 1.2, ny + W.RAIL_RISE + 2.0),
                                      (nx + 5.6, ny + W.RAIL_RISE + 2.0),
                                      (nx + 5.6, ny + W.RAIL_RISE + 3.4),
                                      (nx - 1.2, ny + W.RAIL_RISE + 3.4)]),
              W.D["rail_post"] + 0.15, shade(P.RAIL, 1.55), ink=shade(P.RAIL, 0.55))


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
