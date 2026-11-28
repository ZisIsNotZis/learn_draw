"""Figure A, the carrier: in PROFILE, facing the beam's far end, both hands under the beam.

Why profile and not the back view the published slice used. A back view of a person holding a beam
against the chest puts the whole arm behind the load: measured on this frame's r1-r10, the beam cut
every forearm and left two hands floating at its lower edge, and the shoulder-to-hand connection —
the thing that says the weight is going into a body — was invisible. In profile the same pose shows
the trunk's lean, the arm's line and the wrist's place in one silhouette, which is what this frame
has to communicate.

Three claims, and `handoff/checks.py` turns each into a number the build refuses to break:

  1. THE LEAN: the trunk tips 9 deg BACK over the heels (`A_BEND`), and it is drawn as a profile
     whose hip and shoulder are separate joints, so the lean is the silhouette and not a caption.
     A person carrying weight in front of them leans away from it; a person standing beside
     something does not. That is the difference between A and B, and it is two numbers.
  2. THE HANDS ARE UNDER THE BEAM: each hand's palm is below the beam's lowest drawn edge and only
     its fingertips come up onto the side band, so the beam covers part of the skin. See
     `handoff_grip.py` for why that, and not a palm painted on the face, is what reads as holding.
  3. THE BEAM IS AGAINST THE BODY: its axis at the chest is between the hips and the shoulders, so
     the load's mass has a body to go into instead of hanging off two wrists.

The knee is bent under the load and the rear heel is flat: the stance has to look like it is resisting
something. The head is turned down the beam towards the trestle, because the third question — where
is this going — is partly answered by where the carrier is looking.
"""
import math

from . import handoff_grip as G
from . import swatch as P
from . import world as W
from .cel import blob, rect, sharp, smooth, taper
from .figure import elbow, ink, shade, toward

COAT = P.COAT_A


def _profile_torso(hip, neck):
    """The coat as a leaning profile: chest in front, back behind, hem level with the floor."""
    fwd, back = 13.0, 12.0
    pts = [(hip[0] - back, hip[1] - 9.0),                       # back hem
           (hip[0] - back - 1.4, hip[1] + 16.0),                # lumbar
           (neck[0] - back + 1.0, neck[1] - 10.0),              # shoulder blade
           (neck[0] - 5.0, neck[1] + 0.4),                      # the neck's back
           (neck[0] + 3.6, neck[1] - 2.0),                      # the neck's front
           (neck[0] + fwd - 4.0, neck[1] - 15.0),               # the chest's top
           (hip[0] + fwd + 1.0, hip[1] + 6.0),                  # the belly
           (hip[0] + fwd - 0.6, hip[1] - 9.0)]                  # front hem
    return pts


def legs(cel):
    hip = W.A_HIP
    # near leg (the reader's side, facing +x) and far leg: in profile the far one is a value step
    # darker and slightly behind, which is enough to say "two legs" without suggesting a straddle.
    for tag, dx, knee_bow, depth, fill in (
            ("a-leg-far", -7.0, 3.0, W.D["a_trunk"] + 0.6, shade(P.TROUSER_A, 0.84)),
            ("a-leg-near", 3.0, 6.0, W.D["a_trunk"] + 0.4, P.TROUSER_A)):
        foot = (W.A_FEET[0] + dx, W.A_FEET[1])
        knee = toward(hip, foot, 0.5)
        knee = (knee[0] + knee_bow, knee[1])      # the knee comes forward under the load
        spine = [hip, knee, toward(knee, foot, 0.6), (foot[0], foot[1] + 3.0)]
        cel.piece(tag, smooth(taper(spine, [8.4, 7.2, 5.6, 5.0]), 3), depth, fill, ink=ink(fill))
        # the boot in profile: toe forward of the ankle, heel behind it. A shoe pointing along +x is
        # what says which way this figure faces; a symmetrical blob says nothing.
        cel.piece(tag + "-boot", smooth(
            [(foot[0] - 6.6, foot[1] + 3.0), (foot[0] + 9.4, foot[1] + 2.6),
             (foot[0] + 10.0, foot[1] - 0.4), (foot[0] - 6.2, foot[1] - 1.0)], 3),
            depth + 0.2, P.BOOT, ink=ink(P.BOOT))
        cel.piece(tag + "-contact", [(foot[0] - 8.0, W.FLOOR_Y + 0.4), (foot[0] + 11.5, W.FLOOR_Y + 0.4),
                                     (foot[0] + 9.0, W.FLOOR_Y - 2.6), (foot[0] - 7.6, W.FLOOR_Y - 2.6)],
                  W.D["floor"] + 0.6, shade(P.FLOOR, 0.72), ink=None)


def trunk(cel):
    hip, neck = W.A_HIP, W.A_NECK
    body = _profile_torso(hip, neck)
    cel.piece("a-coat", smooth(body, 3), W.D["a_trunk"], COAT, shade=shade(COAT, 1.10),
              ink=ink(COAT))
    # the hem's line, level with the floor: the second cheapest way to make a lean visible, because
    # it is the one line on the figure that does not lean.
    cel.piece("a-hem", rect(hip[0] - 12.0, hip[1] - 9.4, hip[0] + 13.2, hip[1] - 7.6),
              W.D["a_trunk"] + 0.3, shade(COAT, 0.78), ink=None)
    # the coat's front edge: one line down the chest, so the profile has a front and a back and the
    # lean is readable as a lean of the whole body
    cel.piece("a-front", sharp([(neck[0] + 3.0, neck[1] - 3.0), (neck[0] + 4.4, neck[1] - 3.4),
                                (hip[0] + 12.4, hip[1] + 6.0), (hip[0] + 11.0, hip[1] + 6.2)]),
              W.D["a_trunk"] + 0.5, shade(COAT, 0.68), ink=None)


def head(cel):
    neck = W.A_NECK
    rx, ry = W.A_HEAD_R
    # the head sits FORWARD of the neck and tipped down towards the beam's far end: the direction of
    # travel is on the face, and a face in profile is one contour plus one mark.
    cx, cy = neck[0] + 2.4, neck[1] + ry - 2.6
    cel.piece("a-neck", rect(neck[0] - 4.0, neck[1] - 5.0, neck[0] + 4.0, neck[1] + 1.6),
              W.D["a_trunk"] + 0.2, P.SKIN_SH, ink=ink(P.SKIN_SH))
    cel.piece("a-head", blob((cx, cy), rx, ry, n=22, rot=math.radians(-8.0)),
              W.D["a_trunk"] + 0.4, P.SKIN, shade=shade(P.SKIN, 0.90), ink=ink(P.SKIN))
    # hair over the back and top: in profile the hair is what tells a head's front from its back
    cel.piece("a-hair", blob((cx - 3.0, cy + 3.4), 8.0, 8.2, n=18, rot=math.radians(10.0)),
              W.D["a_trunk"] + 0.5, shade(P.COAT_A, 0.55), ink=None)
    # one brow and one eye on the leading side, and a short nose: three small marks, in profile only
    cel.piece("a-nose", sharp([(cx + rx - 0.6, cy + 1.4), (cx + rx + 2.2, cy + 0.2),
                               (cx + rx - 0.8, cy - 1.2)]), W.D["a_trunk"] + 0.6,
              shade(P.SKIN, 0.92), ink=None)
    cel.piece("a-eye", rect(cx + 2.2, cy + 1.6, cx + 4.4, cy + 3.0), W.D["a_trunk"] + 0.6,
              shade(P.SKIN, 0.42), ink=None)


def arms(cel):
    """Both forearms under the beam, elbows low and BEHIND the load's plane."""
    out = {}
    for tag, sx, hx, depth, fill, side in (
            ("a-arm-far", W.A_SHOULDER_X[0], W.A_HAND_X[0], W.D["a_sleeve"] + 0.5,
             shade(COAT, 0.86), -1.0),
            ("a-arm-near", W.A_SHOULDER_X[1], W.A_HAND_X[1], W.D["a_sleeve"], COAT, +1.0)):
        shoulder = (sx, W.A_SHOULDER_Y)
        # Solve to the cuff, where the sleeve overlaps the palm.
        wrist = (hx, G.wrist_line_y(W.under_y(hx)) + 0.6)
        # the elbow hangs BELOW the beam's own lowest edge, which is where an elbow is when a load
        # is cradled: the forearm then runs under the beam and the upper arm comes up behind it. The
        # first version put the elbow out beside the chest and the arm crossed the beam's face,
        # which is the failure the published slice records over fourteen revisions.
        under_sh = W.under_y(shoulder[0])
        e = elbow(shoulder, wrist, (shoulder[0] - 16.0 * side, under_sh - 9.0),
                  W.A_UPPER, W.A_FORE)
        cel.piece(tag + "-upper", smooth(taper([shoulder, e], [6.8, 5.6]), 3),
                  W.D["a_upper"], fill, ink=ink(fill))
        fore = [e, toward(e, wrist, 0.35), toward(e, wrist, 0.72), wrist]
        cel.piece(tag + "-fore", smooth(taper(fore, [5.6, 5.0, 4.6, 4.2]), 3), depth, fill,
                  ink=ink(fill))
        near_end = [toward(e, wrist, 0.55), toward(e, wrist, 0.78), toward(e, wrist, 0.94)]
        # Narrower sleeve layer at the wrist.
        cel.piece(tag + "-fore-near", smooth(taper(near_end, [4.4, 3.0, 2.2]), 3),
                  W.D["a_hand"] - 0.2, fill, ink=ink(fill))
        # the cuff is SHORT and sits behind the palm: at the old size (8.8 x 5.0 cm) its lower
        # edge showed under the hand as a dark bar and the palm read as a patch on a shelf. The
        # hand covers this one completely (`D["a_hand"]` 26.5 > the cuff's 25.5), and the sleeve
        # still ends on a band of darker cloth at the wrist.
        cel.piece(tag + "-cuff", rect(wrist[0] - 3.0, wrist[1] + 0.4, wrist[0] + 3.0, wrist[1] + 2.4),
                  depth + 0.5, shade(fill, 0.70), ink=None)
        out[tag] = dict(elbow=e, wrist=wrist, depth=depth, hand_x=hx, fill=fill)
    return out


def hands(cel, arms):
    for tag, a in arms.items():
        G.support_hand(cel, tag.replace("arm", "hand"), a["hand_x"], W.D["a_hand"],
                       W.under_y(a["hand_x"]), near=tag.endswith("near"))
        # Bring cloth over the heel of the hand to form a visible wrist seam.
        base = G.hand_bottom_y(W.under_y(a["hand_x"]))
        line = G.wrist_line_y(W.under_y(a["hand_x"]))
        w0 = a["hand_x"] - 4.2
        w1 = a["hand_x"] + 4.2
        cel.piece(tag + "-sleeve-over-wrist", smooth([
            (w0 - 0.6, base - 1.2), (w0, line),
            (w1, line + 2.0), (w1 + 0.6, base - 1.0)], 2),
            W.D["a_hand"] + G.PALM_FWD + 0.15, a["fill"], ink=None)
