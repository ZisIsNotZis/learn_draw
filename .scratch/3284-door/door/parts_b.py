"""Figure B: the person coming in, both hands on a folded chair. Drawn in the opening, so the
bright outside shows round it: this figure's job is to be a silhouette."""
import math

import numpy as np

from . import swatch as P
from . import world as W
from .cel import blob, sharp, smooth, taper
from .figure import elbow, ink, shade, toward

COAT = P.COAT_B
RIM = P.RIM_B


def _rim(cel, name, spine, widths, depth, steps=3, grow=1.1):
    cel.piece(name, smooth(taper(spine, [w + grow for w in widths]), steps), depth - 0.2,
              RIM, ink=None)


def legs(cel):
    hip = W.B_HIP
    # the back leg is the one still on the threshold side; the front leg is already down
    # R24: the spine used to end at the sole itself (y=0), and a tapered spine carries a rounded
    # end cap of ~0.7 of its half-width — so the far leg's cap hung 3 cm BELOW the sole and was
    # drawn over the floor plane (legs are nearer than the floor). At 1:1 that is a dark tongue
    # under the threshold, and it is the residue of the viewer's "the near shoe goes through the
    # threshold". A leg stops at the boot's ankle; the boot closes the shape.
    back = [hip, toward(hip, W.B_FOOT_BACK, 0.5), (-143.0, 45.0), (-141.5, 7.4)]
    # R23: the stride is the frame's one unambiguous verb. With both legs built out of the same
    # hip, the two feet landed 4 px apart in height and one shoe sat flat on a dark floor: a
    # reader cannot tell walking from standing. The front leg now steps out of the opening and is
    # still coming down — ankle and boot lifted, sole clear of the boards — so the body is mid-step
    # and has nowhere to be but in. The back foot stays planted in the doorway, a foot's length
    # behind, which is the "coming through" half of the same sentence.
    front = [hip, (-119.0, 63.0), (-112.0, 29.0), (W.B_FOOT_FRONT[0] - 1.5, 6.6)]
    cel.piece("b-leg-far", smooth(taper(back, [7.6, 6.8, 5.6, 4.6]), 3), W.D["b_leg_far"],
              shade(COAT, 0.86), ink=ink(COAT))
    # R10: a raised rear heel (tried in R8/R9) is invisible here — 1.5 cm is 5 px and the dark
    # boot sits against the darker floor shadow, so all the lift did was leave the far foot a
    # stub. Reverted. Direction of travel stays a stated guess instead of a forced cue.
    # R24: the sole closed at y=0.0..0.2 and every piece carries a 1.5 px ink backing that grows
    # OUTSIDE the outline, so the boot's black edge reached ~2 px below the floor line — a dark
    # tongue under the threshold plate, the last place the one continuous horizontal in the picture
    # broke. The sole is raised to 0.5 cm: it now rests on the plate's top, and its ink stays above
    # the plate's own bottom edge.
    # R31: the trailing boot rolls onto its toe. R10/R23 tried a lifted heel twice at 1.4 cm and
    # reported it invisible; that measurement was taken under a body standing straight up, where a
    # heel in the air is the only cue and it is 5 px. Here the trunk leans 6 cm ahead of the hip, so
    # the lift is the continuation of a line the reader is already following.
    cel.piece("b-boot-far", smooth([(-145.0, 5.0), (-137.0, 6.9), (-136.0, 3.4), (-136.6, 0.6),
                                    (-144.6, -0.4)], 3), W.D["b_boot_far"], shade(P.BOOT, 0.9),
              ink=ink(P.BOOT))
    cel.piece("b-leg-near", smooth(taper(front, [7.8, 6.8, 5.6, 4.4]), 3), W.D["b_leg_near"],
              COAT, ink=ink(COAT))
    # R26: the sole was closed at y=1.6 and sat on the boards, so a figure carrying a chair through
    # a door was drawn standing still in it. The front boot now hangs 3.4 cm off the floor, which at
    # 3.6 px/cm is 12 px — visible at 1:1 rather than the 5 px that R10 threw away — and its shadow
    # stays where the foot was going to land, so the lift reads as travel and not as a stub.
    cel.piece("b-boot-near", smooth([(-118.4, 14.4), (-109.4, 13.8), (-108.2, 10.0),
                                     (-109.6, 6.4), (-117.6, 7.2), (-119.0, 10.4)], 3),
              W.D["b_boot"], P.BOOT,
              ink=ink(P.BOOT))
    # the landing shadow, on the boards beneath the lifted sole: flatter and darker than the boot,
    # at floor depth so the boot is unambiguously above it
    cel.flat("b-boot-shadow", [(-118.0, 0.3), (-108.6, 0.3), (-108.0, 2.4), (-117.4, 2.8)],
             W.D["floor"] + 2.2, shade(P.FLOOR, 0.62))


def body(cel):
    hip = W.B_HIP
    # the long wet coat: one mass from the shoulders to below the knee
    coat = [(hip[0] + 8.6, hip[1] + 4.0), (hip[0] - 8.4, hip[1] + 4.0),
            (hip[0] - 8.0, hip[1] - 30.0), (hip[0] - 2.0, hip[1] - 38.0),
            (hip[0] + 6.0, hip[1] - 30.0)]
    cel.piece("b-coat-skirt", smooth(coat, 3), W.D["b_coat"], COAT, shade=shade(COAT, 1.10),
              ink=ink(COAT))
    trunk = [(hip[0] + 7.4, hip[1] + 2.0), (hip[0] - 7.2, hip[1] + 2.0),
             (W.B_SHOULDER_FAR[0] - 1.6, W.B_SHOULDER_FAR[1] + 2.0),
             (W.B_SHOULDER_NEAR[0] + 2.2, W.B_SHOULDER_NEAR[1] + 4.0)]
    cel.piece("b-coat-body", smooth(trunk, 3), W.D["b_coat"] + 0.3, COAT,
              shade=shade(COAT, 1.12), ink=ink(COAT))
    # R6: B's head floated. trunk, collar and hood ended between y=145 and y=150, the hood's
    # underside shows the bright outside through a band of background, and the head read cut off.
    # The bridge is one dark piece BEHIND B (depth -4.2 < b_coat -4.0): it covers a hole and can
    # never become a collar or a scarf in front of the coat. Trunk, bridge and hood all use COAT,
    # so with no ink between them they fuse into one silhouette.
    # R31b: a bridge has to be built from both ends. This used to be a rectangle measured from the
    # hip; when r31 leaned the head 9 cm ahead of the hip, the rectangle stayed put and showed a bare
    # square of coat colour beside the hood on the bright outside. It now runs from the shoulder line
    # (which the trunk also uses) to the head, so it is behind the hood whatever the lean is.
    sy = W.B_SHOULDER_FAR[1] - 6.0
    hx, hy = W.B_HEAD
    cel.piece("b-neck", sharp([(W.B_SHOULDER_FAR[0] + 1.0, sy),
                               (W.B_SHOULDER_NEAR[0] + 3.6, sy),
                               (hx + 5.6, hy - 7.0), (hx - 4.2, hy - 6.0)]),
              W.D["b_coat"] - 0.2, COAT, ink=None)


def arms_and_chair(cel):
    """Both hands grip the chair's top rail; the chair hangs between them at hip height."""
    far_sh = W.B_SHOULDER_FAR
    near_sh = W.B_SHOULDER_NEAR
    far_hand = W.B_HAND_FAR
    near_hand = W.B_HAND_NEAR
    # far arm: down the far side of the body, its hand on the rail's back end
    el_f = elbow(far_sh, far_hand, (far_sh[0] - 14.0, far_sh[1] - 18.0), 31.0, 27.0)
    el_n = elbow(near_sh, near_hand, (near_sh[0] + 16.0, near_sh[1] - 20.0), 31.0, 27.0)
    # R4: an OPEN chair, carried in both hands at hip height, drawn as an opaque object.
    # R2's folded frame was outline-only, so B's coat showed through it and both cold readers
    # read a window sash or scaffolding. R3 filled the whole span seat-to-hinge and the result
    # read as a tray, because a single slab has no furniture-specific cue. What reads as a chair
    # is the stack, top to bottom: a top rail the hands close on, an opaque back between two
    # stiles, a lighter seat band that turns the corner, and four legs hanging free below it.
    # The legs hanging in air are correct — the chair is being carried, not standing.
    x0, x1 = W.CH_BACK_X - 1.2, W.CH_FRONT_X + 1.2
    y = W.CH_RAIL_Y
    seat_top = y - 17.0
    seat_bot = y - 21.5
    leg_bot = y - 44.0
    # the back: an opaque panel between the two stiles, so nothing behind it shows through
    cel.piece("chair-back", sharp([(x0 + 1.2, y - 1.6), (x1 - 1.2, y - 1.6),
                                   (x1 - 1.2, seat_top + 0.4), (x0 + 1.2, seat_top + 0.4)]),
              W.D["chair_seat_r2"] - 0.6, shade(P.CHAIR, 0.92), ink=ink(P.CHAIR))
    # two back slats: verticals in a slightly darker wood, the cheapest cue that this is a back
    for i, sx in enumerate((x0 + 6.0, x1 - 8.0)):
        cel.piece(f"chair-slat-{i}", sharp([(sx, y - 2.4), (sx + 2.0, y - 2.4),
                                            (sx + 2.0, seat_top + 1.2), (sx, seat_top + 1.2)]),
                  W.D["chair_seat_r2"] - 0.4, shade(P.CHAIR, 0.70), ink=None)
    # the seat: a wide band in the lightest wood, the plane that turns the corner
    cel.piece("chair-seat", sharp([(x0 - 0.6, seat_top + 0.4), (x1 + 0.6, seat_top + 0.4),
                                   (x1 + 0.6, seat_bot), (x0 - 0.6, seat_bot)]),
              W.D["chair_seat_r2"] + 0.2, P.CHAIR_LIGHT, ink=ink(P.CHAIR))
    # the seat's front edge: a darker line along its bottom, so the band is a surface at an angle
    cel.piece("chair-seat-edge", sharp([(x0 - 0.6, seat_bot), (x1 + 0.6, seat_bot),
                                        (x1 + 0.6, seat_bot - 1.4), (x0 - 0.6, seat_bot - 1.4)]),
              W.D["chair_seat_r2"] + 0.4, shade(P.CHAIR, 0.66), ink=ink(P.CHAIR))
    # the top rail: the one bar both hands close on, so it is the brightest wood in the object
    cel.piece("chair-top-rail", sharp([(x0 - 0.8, y + 2.2), (x1 + 0.8, y + 2.2),
                                       (x1 + 0.8, y - 1.6), (x0 - 0.8, y - 1.6)]),
              W.D["chair_rail_r2"], P.CHAIR_LIGHT, ink=ink(P.CHAIR))
    # R6: the BACKREST, rising above the rail the hands grip. R4's chair had nothing above that
    # rail, and both cold readers said so in almost the same words: "no backrest above the rail
    # the hands grip, so 'chair' is a stretch — it reads as a backless seat", "first take was a
    # small crate or side table". Everything the object had was *below* the grip, so the grip
    # point read as the object's top. A carried chair is gripped at the seat's front rail with
    # the back standing above and behind the hands; that is the shape added here. The panel is
    # opaque and the gaps behind it are B's own dark coat, so this cannot repeat R2's failure
    # (an open frame showing the bright outside through it, read as a window sash).
    # R7: an open back, not a solid one. R6 filled the panel from the grip rail to the crest and
    # it read as a box or a cabinet: a brown slab lying on a dark coat has no shape of its own.
    # What says "chair back" is a frame with GAPS in it — and here the gaps are safe, because
    # what shows through them is B's own dark coat, not the bright outside. (R2 failed precisely
    # because its open frame sat over the lit opening: the holes went bright and it read as a
    # window sash.) So: two uprights, a crest rail, one mid rail, and dark air between them.
    back_top = y + 15.4
    for i, sx in enumerate((x0 + 0.6, x1 - 3.2)):
        cel.piece(f"chair-back-upright-{i}", sharp([(sx, y + 1.4), (sx + 2.6, y + 1.4),
                                                    (sx + 2.6, back_top), (sx, back_top)]),
                  W.D["chair_seat_r2"] - 0.3, shade(P.CHAIR, 0.80), ink=ink(P.CHAIR))
    for i, (ry, rh) in enumerate(((back_top - 0.6, 2.6), (y + 6.6, 1.9))):
        cel.piece(f"chair-back-rail-{i}", sharp([(x0 + 0.6, ry), (x1 - 0.6, ry),
                                                 (x1 - 0.6, ry + rh), (x0 + 0.6, ry + rh)]),
                  W.D["chair_seat_r2"] - 0.35, shade(P.CHAIR, 0.88), ink=ink(P.CHAIR))
    # the crest: bright, because it is the highest wood and catches the outside light
    cel.piece("chair-crest", sharp([(x0 - 0.2, back_top + 2.0), (x1 + 0.2, back_top + 2.0),
                                    (x1 + 0.2, back_top + 5.0), (x0 - 0.2, back_top + 5.0)]),
              W.D["chair_seat_r2"] - 0.1, P.CHAIR_LIGHT, ink=ink(P.CHAIR))
    # the two stiles: the back's outer uprights, running from the rail down past the seat
    for i, sx in enumerate((x0 + 0.2, x1 - 1.8)):
        cel.piece(f"chair-stile-{i}", sharp([(sx, y - 1.4), (sx + 1.6, y - 1.4),
                                             (sx + 1.6, seat_bot), (sx, seat_bot)]),
                  W.D["chair_leg_r2"] + 0.3, shade(P.CHAIR, 0.86), ink=ink(P.CHAIR))
    # four legs hanging below the seat: near pair wider, far pair inset, each with a small foot
    for i, (lx, lean) in enumerate(((x0 + 1.0, -0.6), (x1 - 2.6, 0.6),
                                    (x0 + 4.2, -1.4), (x1 - 5.8, 1.4))):
        far = i >= 2
        base = W.D["chair_leg_r2"] + (0.0 if far else 0.5)
        tone = shade(P.CHAIR, 0.72 if far else 0.90)
        cel.piece(f"chair-leg-{i}", sharp([(lx, seat_bot - 0.2), (lx + 1.6, seat_bot - 0.2),
                                           (lx + 1.6 + lean, leg_bot), (lx + lean, leg_bot)]),
                  base, tone, ink=ink(P.CHAIR))
        cel.piece(f"chair-foot-{i}", sharp([(lx + lean - 0.6, leg_bot + 0.2),
                                            (lx + lean + 2.2, leg_bot + 0.2),
                                            (lx + lean + 2.2, leg_bot - 1.4),
                                            (lx + lean - 0.6, leg_bot - 1.4)]),
                  base + 0.2, shade(P.CHAIR, 0.78), ink=ink(P.CHAIR))
    for side, sh, el, hand, depth, tone in (
            ("far", far_sh, el_f, far_hand, W.D["b_arm_far"], shade(COAT, 0.9)),
            ("near", near_sh, el_n, near_hand, W.D["b_arm_near"], COAT)):
        cel.piece(f"b-arm-{side}", smooth(taper([toward(sh, el, 0.45), el, hand],
                                                [4.4, 3.8, 3.0]), 3), depth, tone, ink=ink(COAT))
    for side, (ex, hand), depth in (("far", (el_f, far_hand), W.D["b_hand_far"]),
                                    ("near", (el_n, near_hand), W.D["b_hand_near"])):
        hx, hy = hand
        cel.piece(f"b-hand-{side}", smooth([(hx - 2.4, hy + 2.6), (hx + 2.6, hy + 2.8),
                                            (hx + 2.8, hy - 2.0), (hx - 2.4, hy - 2.2)], 3),
                  depth, P.SKIN_B, ink=ink(P.SKIN_B))
        # the knuckles: three short bumps on the hand's back, the read of "gripping"
        for i in range(3):
            kx = hx - 1.4 + i * 1.5
            cel.piece(f"b-knuckle-{side}{i}", blob((kx, hy + 1.6), 0.65, 0.45, 10),
                      depth + 0.15, shade(P.SKIN_B, 1.15), ink=None)
    return dict(far=el_f, near=el_n)


def head(cel):
    hx, hy = W.B_HEAD
    # R23: the face was turned BACK into the opening — nose pointing left, out at the weather he
    # came from. Every cold reader who reported a direction read the frame as departure, and the
    # profile was the reason: a figure walking into a room does not look over his shoulder at the
    # sky. Everything below is the same head mirrored about the skull's own centre, so the hood,
    # skin, rim and ink are untouched and only the direction of the gaze moves.
    cel.piece("b-hood", smooth([(hx - 5.6, hy - 4.0), (hx - 1.0, hy + 7.4), (hx + 6.2, hy + 6.0),
                                (hx + 8.4, hy - 0.6), (hx + 6.0, hy - 7.0), (hx - 0.4, hy - 8.2),
                                (hx - 5.4, hy - 6.0)], 3), W.D["b_hair"], P.HOOD_B,
              ink=ink(P.HOOD_B))
    cel.piece("b-face", smooth([(hx + 6.2, hy - 3.6), (hx + 3.0, hy + 3.6), (hx - 2.0, hy + 3.0),
                                (hx - 2.4, hy - 3.4), (hx + 1.0, hy - 6.4), (hx + 5.0, hy - 6.0)],
                               3), W.D["b_head"], P.SKIN_B, ink=ink(P.SKIN_B))
    # the nose breaks the face's silhouette against the bright outside: the one place the
    # entering figure's profile has to read
    cel.piece("b-nose", [(hx + 6.0, hy + 0.8), (hx + 7.4, hy - 1.6), (hx + 5.8, hy - 2.2),
                         (hx + 5.2, hy - 1.4)], W.D["b_head"] + 0.3, P.SKIN_B,
              ink=ink(P.SKIN_B))
    cel.piece("b-eye", [(hx + 4.6, hy + 0.6), (hx + 3.2, hy + 1.0), (hx + 2.8, hy + 0.2),
                        (hx + 4.4, hy - 0.2)], W.D["b_head"] + 0.6, ink(P.HAIR_B), ink=None)
    # the hood's rim catches the outside light: a thin bright edge on the crown. R23 mirrored the
    # face and this with it, and the rim came off the hood as a floating grey slash (seen at 5x).
    # The light still comes from the opening, so the rim keeps its side; only the gaze turns.
    cel.piece("b-rim-crown", [(hx - 1.4, hy + 8.0), (hx + 6.2, hy + 6.4), (hx + 6.8, hy + 5.0),
                              (hx - 1.0, hy + 6.8)], W.D["b_hair"] + 0.2, RIM, ink=None)


def drips(cel):
    """Water leaving the chair's lowest point. Each drip is a separate piece at its own depth so
    the engine can put one in front of the chair's leg and the next behind it.

    R13 moved these to x=-115; R20 removed them. The chair hangs in front of B's body, so there
    is no x under the chair where the background is not B's own near-black trouser — moving the
    drops sideways only moved the fake seam. Both cold readers had called the white line down the
    leg their weakest mark in the frame ("it reads as a seam or a scratch in the picture"), and
    that line was these drops. Water on the chair is now carried by the beads that sit ON the
    rail — where a white dot has the wood behind it, not cloth — and by the puddles on the boards.
    Dropping a cue that cannot be drawn correctly beats keeping a cue that reads as an error.
    """
    # beads still hanging from the rail's under-side: white on wood, the one place a water drop has
    # a background it can be read against at this scale
    for i, bx in enumerate((-118.2, -114.4, -110.8)):
        cel.piece(f"bead-{i}", blob((bx, W.CH_SEAT_Y - 6.0), 0.55, 0.8, 10),
                  W.D["chair"] + 2.0, P.WATER, ink=None)
