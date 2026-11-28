"""Beam contact silhouettes. The carrier hooks up over the lower edge; the guide reaches down over the top."""
from . import swatch as P
from . import world as W
from .cel import sharp, smooth
from .figure import ink, shade

SKIN = P.SKIN
FINGERTIP_BELOW_CM = 2.6

PALM_W_PX = 25.0
PALM_H_PX = 23.0
FAR_W_SCALE = 0.92
FAR_H_SCALE = 0.88
GRIP_ABOVE_PX = 0.6
FAR_GRIP_SCALE = 0.82
PALM_FWD = 0.9
SHADE_BAND = 0.50
WRIST_UP_PX = 4.6

# Each lobe uses fractions across the palm, and a tip rise in pixels from the profile baseline.
HAND_FINGERS_PX = ((0.10, 0.40, 8.0), (0.47, 0.78, 10.6))
HAND_FINGERS_FAR_PX = ((0.15, 0.53, 6.6), (0.58, 0.87, 9.0))
HAND_VALLEY_PX = 1.4
HAND_THUMB_PX = 3.6


def hand_bottom_y(under_edge):
    """Shared baseline for placing the sleeves beneath the carrier's hands."""
    return under_edge - (PALM_H_PX + 1.2) / W.SCALE


def wrist_line_y(under_edge):
    """Cloth overlaps the heel of the hand; the arm solves to the resulting cuff."""
    return hand_bottom_y(under_edge) + WRIST_UP_PX / W.SCALE


def support_hand(cel, tag, hx, depth, under_edge, *, near, shadow_depth=None):
    """Draw a single palm silhouette with only the tips rising over the lower edge."""
    px = 1.0 / W.SCALE
    w = PALM_W_PX * px * (1.0 if near else FAR_W_SCALE)
    h = PALM_H_PX * px * (1.0 if near else FAR_H_SCALE)
    top = under_edge + GRIP_ABOVE_PX * px * (1.0 if near else FAR_GRIP_SCALE)
    x0, x1 = hx - 0.5 * w, hx + 0.5 * w

    def X(t):
        # Mirror the orientation, but use a separate lobe profile for the far hand.
        return (x0 + (x1 - x0) * t) if near else (x1 - (x1 - x0) * t)

    fingers = HAND_FINGERS_PX if near else HAND_FINGERS_FAR_PX
    valley = HAND_VALLEY_PX * px           # the gap between two fingers, above the beam's own line
    pts = []
    for i, (a, b, rise) in enumerate(fingers):
        tip = top + rise * px
        if i == 0:
            pts += [(X(a - 0.035), top - 1.2 * px)]      # the web on the outboard side
        pts += [(X(a - 0.020), top + valley),            # the valley, above the wood's dark line
                (X(a + 0.012), tip - 1.8 * px),          # the tongue's left shoulder
                (X(a + 0.045), tip), (X(b - 0.045), tip),  # its rounded tip
                (X(b - 0.012), tip - 1.8 * px),
                (X(b + 0.020), top + valley)]             # back down into the next gap
    # the thumb: outboard, WIDER and LOWER than the outermost finger, joined by the deepest web -
    pts += [(X(0.86), top - 0.6 * px), (X(0.91), top + HAND_THUMB_PX * px),
            (X(0.985), top + 2.4 * px), (X(0.995), top - 2.2 * px)]
    # Taper the heel of the palm toward the cuff.
    pts += [(X(0.93), top - h * 0.34), (X(0.90), top - h * 0.62),
            (X(0.79), top - h * 0.86), (X(0.66), top - h),
            (X(0.44), top - h), (X(0.31), top - h * 0.88),
            (X(0.16), top - h * 0.62), (X(0.07), top - h * 0.30)]
    # Shade the same silhouette rather than laying a separate patch over the palm.
    cel.piece(tag, sharp(pts), depth + PALM_FWD, SKIN, shade=shade(SKIN, 0.87), ink=ink(SKIN),
              band=SHADE_BAND)
    # Place the contact tone behind the hand silhouette.
    sd = shadow_depth if shadow_depth is not None else depth - 0.15
    cel.piece(tag + "-contact", sharp(
        [(X(0.06), top - 0.2 * px), (X(0.94), top - 0.9 * px),
         (X(0.94), top - 1.9 * px), (X(0.06), top - 1.1 * px)]), sd, shade(SKIN, 0.62), ink=None)
    return pts


def guide_hand(cel, tag, wrist, hx, depth, top_edge, shadow_depth=None):
    """A palm resting ON a beam whose highest drawn edge at `hx` is `top_edge` (world cm).

    The mirror of `support_hand`: the palm's mass sits ABOVE the beam against background and the
    fingertips come down over its edge, so the beam's TOP contour cuts across the skin. Same shape
    rules — three lobes, side thumb, one inked silhouette.
    """
    tip = top_edge - FINGERTIP_BELOW_CM   # the fingertips, this far down onto the beam's face
    knuckle = top_edge + W.B_KNUCKLE_ABOVE_TOP_CM   # the knuckles, well above the beam's top
                                          # edge, so the palm's mass is against BACKGROUND and
                                          # reads as a palm. Read from world.py so the report and
                                          # the drawing are the same number.
    heel = wrist[1] + 0.6
    # The hand is anchored at the WRIST, not at the beam: its inner edge starts where the sleeve
    # ends, so no cuff can be drawn over the palm (measured on r14: the cuff rectangle covered
    # two thirds of the guiding palm and it vanished).
    a = wrist[0] - 1.2
    b = a + 10.4                 # 10.4 cm = 25 px across: wider than the sleeve (14 px), so the
                                 # palm shows on both sides of its own cuff (r16: 8.2 cm stayed
                                 # inside the sleeve's width and read as a cuff-fringe)

    def X(t):
        return a + (b - a) * t

    pts = [(X(0.00), heel - 0.8),
           (X(0.02), knuckle + 0.4),
           (X(0.08), knuckle + 1.0),
           (X(0.16), tip + 0.2), (X(0.20), tip),        # the index finger coming over the edge
           (X(0.34), tip), (X(0.38), tip + 1.4),         # lobe 1, notch
           (X(0.50), tip), (X(0.54), tip + 1.4),         # lobe 2
           (X(0.66), tip), (X(0.70), tip + 1.5),         # lobe 3
           (X(0.80), tip + 0.6),
           (X(0.88), knuckle + 0.6),
           (X(1.02), knuckle - 0.2),                    # the thumb's crest, below the knuckles
           (X(1.04), knuckle - 2.4),
           (X(0.92), heel - 0.6),
           (X(0.60), heel - 1.0)]
    cel.piece(tag, smooth(pts, 2), depth, SKIN, shade=shade(SKIN, 0.87), ink=ink(SKIN))
    for k, t in enumerate((0.37, 0.53, 0.69)):
        cel.piece(f"{tag}-notch-{k}", smooth(
            [(X(t) - 0.28, tip + 1.2), (X(t) + 0.28, tip + 1.2),
             (X(t) + 0.28, tip + 2.2), (X(t) - 0.28, tip + 2.2)], 1), depth + 0.15,
            shade(SKIN, 0.66), ink=None)
    sd = shadow_depth if shadow_depth is not None else 0.5 * (depth + W.D["beam"])
    cel.piece(f"{tag}-contact", smooth(
        [(X(0.16), tip + 0.6), (X(0.84), tip + 0.6),
         (X(0.84), tip + 0.05), (X(0.16), tip + 0.05)], 1), sd,
        shade(P.BEAM_LIGHT, 0.78), ink=None)
    return dict(tip=tip, knuckle=knuckle, heel=heel)
