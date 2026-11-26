"""Plate 1 of #3279 — "Unloading": a standing figure lowers a crate from the pier edge
to a receiver's raised hands at a hand-cart below.

Camera, depth, light zones, joint chains and raster come from `limb.py`; this file
chooses only what the picture is. v is depth toward the viewer.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # so a bare `python plate1.py` finds its sibling builder
import limb  # noqa: E402
from limb import Mesh, lerp

HERE = Path(__file__).resolve().parent
PIER_TOP, LOW_TOP = 80, 12
PIER = ((-200, 0, -70), (10, PIER_TOP, -10))   # behind: the sender's level
LOW = ((-200, 0, 0), (150, LOW_TOP, 90))       # in front: the receiver's level
WATER = ((-320, 0, -320), (320, 96, -260))     # farthest band; a wall, not a deck
SENDER = (-40, -18)
SENDER_HIP = PIER_TOP + 96
# The crate hangs just past the pier's front edge, below the sender's chest and
# above the receiver's raised hands: that gap is the "giving" distance.
CRATE = (0, 174, 12)  # crate centre; h chosen by probe_layout.py so both figures keep a bend
CRATE_HALF = 26
RECEIVER = (42, 60)  # beside the deck and nearer the viewer, so the deck is never behind his body

CART = (-10, 10)  # deck centre; probe_layout.py's chosen row: bed x 286..365, body x 377..418
# Why the cart moved (2026-26-11), with the projected numbers. A cart placed *beside* the
# receiver shares no screen x with the crate, so the third distance cannot be seen at all; at
# u=40,v=56 its bed landed at x≈393, still right of the crate (x 298..370). Bed centre at
# u=-26,v=56 projects to x≈344, inside the crate's column: bed x 317..361, crate bottom edge
# x 298..370, lower ground under all of it. The two gaps the picture then shows are box->hands
# (y≈187 vs hands y≈190, a hand's width of daylight) and hands->bed (157 px of daylight down
# to y≈344, through the gap between the receiver's legs and the pier's wall).
UPPER, FORE = 46.0, 44.0  # figure-scaled arm bones: 26+25 was half an arm on a 225-unit figure


def quay(mesh):
    mesh.box('far-water', limb.IRON, *WATER)
    mesh.box('pier-wall', limb.WOOD, *PIER)
    mesh.box('pier-coping', limb.LEDGER,
             (PIER[0][0], PIER_TOP, PIER[0][2]), (PIER[1][0]+3, PIER_TOP+4, PIER[1][2]))
    mesh.box('lower-ground', limb.WOOD, *LOW)
    mesh.box('quay-step', limb.LEDGER,
             (LOW[0][0], LOW_TOP, LOW[0][2]), (LOW[1][0], LOW_TOP+3, LOW[1][2]))


def legs(mesh):
    """Both legs on one vertical; weight on the nearer foot, which is ahead of the
    pier edge, while the far foot stays behind it."""
    u, v = SENDER
    for name, fu, fv, lean in (('near-leg', u+7, v+9, .34), ('far-leg', u-7, v-16, .18)):
        ankle = (fu, PIER_TOP+8, fv)
        knee = (fu-4, PIER_TOP+52, fv-lean*14)
        hip = (u, SENDER_HIP, v-2)
        limb.tube(mesh, name, limb.BREECHES,
                  [(hip, 15, 15), (lerp(hip, knee, .55), 13.5, 13.5), (knee, 11.5, 12.5),
                   (lerp(knee, ankle, .5), 10.5, 10.5), (ankle, 7.4, 7.2)])
        limb.loft(mesh, name+'-foot', limb.BREECHES,
                  [(ankle, 7.2, 6.8), ((fu-8, PIER_TOP+3, fv+3), 7.6, 13.0),
                   ((fu-12, PIER_TOP+1, fv+5), 6.6, 12.4), ((fu-16, PIER_TOP, fv+4), 4.4, 8.0)])


def torso(mesh):
    u, v = SENDER
    base = SENDER_HIP
    limb.loft(mesh, 'pelvis', limb.SMOCK,
              [((u, base-14, v-2), 20, 13), ((u, base, v), 25, 16),
               ((u, base+16, v+2), 23, 15)])
    limb.loft(mesh, 'torso', limb.SMOCK,
              [((u, base+10, v+1), 23, 15), ((u, base+34, v+5), 24, 16),
               ((u, base+58, v+9), 27, 17), ((u, base+78, v+7), 24, 15),
               ((u, base+86, v+4), 13, 11)])
    limb.loft(mesh, 'neck', limb.SKIN,
              [((u, base+82, v+4), 9, 9), ((u, base+94, v+7), 8, 8)])
    # The head leans out over the edge: the sender looks down at the crate. A
    # 34-unit-wide head on a 54-unit torso read as a child's beside an adult.
    # Screen measurement for the lean: head centre projects to x≈252, the crate's centre
    # to x≈326, so the face is 74 px short of the object it holds — a look, not a stare.
    # The pitch is in the rings (each ring's v step is half its h step), not in a rotation.
    limb.loft(mesh, 'head', limb.SKIN,
              [((u, base+90, v+7), 7, 9), ((u, base+96, v+11), 10, 12),
               ((u, base+106, v+12), 13, 14.5), ((u, base+117, v+10), 12.5, 13.5),
               ((u, base+126, v+7), 8.5, 8.5), ((u, base+129, v+6), 1.8, 1.8)])


def crate(mesh):
    cu, ch, cv = CRATE
    mesh.box('crate', limb.CRATE,
             (cu-CRATE_HALF, ch-CRATE_HALF, cv-CRATE_HALF),
             (cu+CRATE_HALF, ch+CRATE_HALF, cv+CRATE_HALF))


def cart(mesh):
    """A hand-cart: bed standing clear of the ground on two upright wheels, with
    handles rising toward the receiver's hand. This is what makes hand->cart read.
    """
    cu, cv = CART
    deck = LOW_TOP + 26
    # The deck is 60 wide and 62 deep, one bed a crate can be set down on; the probe's
    # 30/26 half-extents are exactly this box, so the measured bands describe the drawing.
    mesh.box('cart-bed', limb.WOOD, (cu-30, deck, cv-26), (cu+30, deck+8, cv+26))
    mesh.box('cart-rib', limb.LEDGER, (cu-30, deck+8, cv-26), (cu+30, deck+11, cv-26))
    # Wheels at the deck's own corners (u ±26) and on its near edge, so both stand outside
    # the receiver's body column (x 377..418) and the hand->deck gap is not crossed by iron.
    for wu in (cu-26, cu+26):
        limb.disc(mesh, f'cart-wheel-{wu}', limb.IRON,
                  (wu, LOW_TOP+17, cv+20), (1., 0., 0.), 17, 6)
    for hu in (cu-26, cu+26):
        mesh.box(f'cart-handle-{hu}', limb.IRON,
                 (hu-3, deck+6, cv+20), (hu+3, deck+46, cv+25))
    mesh.box('cart-grip', limb.IRON, (cu-27, deck+42, cv+18), (cu+27, deck+49, cv+27))


def receiver(mesh):
    """Standing on the lower ground, both arms up under the crate."""
    u, v = RECEIVER
    hip = LOW_TOP + 88
    for name, fu in (('r-near-leg', u+8), ('r-far-leg', u-7)):
        limb.tube(mesh, name, limb.BREECHES,
                  [((u, hip, v-2), 14, 14), ((fu, LOW_TOP+44, v+2), 11, 11),
                   ((fu, LOW_TOP+6, v+4), 7, 7)])
    limb.loft(mesh, 'r-pelvis', limb.SMOCK,
              [((u, hip-10, v-2), 17, 11), ((u, hip+2, v), 20, 12)])
    limb.loft(mesh, 'r-torso', limb.SMOCK,
              [((u, hip, v), 19, 12), ((u, hip+22, v+4), 20, 13),
               ((u, hip+40, v+6), 18, 12)])
    limb.loft(mesh, 'r-head', limb.SKIN,
              [((u, hip+38, v+7), 7, 9), ((u, hip+44, v+10), 9, 11),
               ((u, hip+54, v+11), 11, 12), ((u, hip+63, v+9), 8, 9),
               ((u, hip+66, v+8), 1.8, 1.8)])
    # Both forearms rise to within a hand's breadth of the crate's underside.
    for side, hu in ((-1, -18), (1, 20)):
        shoulder = (u+hu*.55, hip+34, v+4)
        hand = (CRATE[0]+hu*.34, CRATE[1]-CRATE_HALF-6, CRATE[2]+2)
        # The elbow's pole is in front of the receiver's own body (v+22), not at the deck's
        # depth: an elbow on the far side of the joint bends the forearm backwards, and one
        # at the body's own depth fanned both forearms across his face.
        elbow = limb.two_bone_elbow(np.array(shoulder), np.array(hand),
                                    np.array((u+hu*1.4, hip+6, v+22)), UPPER, FORE)
        limb.tube(mesh, f'r-arm-{side}', limb.SKIN,
                  [(shoulder, 6.5, 6.5), (elbow, 5.2, 5.2), (hand, 3.6, 3.6)])


def sender_arms(mesh):
    """The lifting arms: both reach forward and down to the crate's top corners."""
    u, v = SENDER
    base = SENDER_HIP
    for side, su, cv in ((-1, -14, -CRATE_HALF), (1, 14, CRATE_HALF)):
        shoulder = (u+su*.8, base+76, v+5)
        hand = (CRATE[0]+su*.9, CRATE[1]+CRATE_HALF+4, CRATE[2]+cv*.8)
        elbow = limb.two_bone_elbow(np.array(shoulder), np.array(hand),
                                    np.array((u+su*1.5, base+40, v+26)), UPPER, FORE)
        limb.tube(mesh, f'arm-{side}', limb.SKIN,
                  [(shoulder, 7.0, 7.0), (elbow, 5.4, 5.4), (hand, 3.8, 3.8)])


def background():
    return ''.join((
        '<defs><linearGradient id="night-air" x2="0" y2="1">'
        '<stop stop-color="#1b2230"/><stop offset=".55" stop-color="#2c3443"/>'
        '<stop offset="1" stop-color="#4a4650"/></linearGradient></defs>',
        f'<rect id="night-air" x="0" y="0" width="{limb.FRAME_W}" '
        f'height="{limb.FRAME_H}" fill="url(#night-air)"/>',
    ))


def build():
    mesh = Mesh()
    quay(mesh)
    legs(mesh)
    torso(mesh)
    cart(mesh)
    receiver(mesh)
    crate(mesh)
    sender_arms(mesh)
    return mesh


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE/'out')
    args = parser.parse_args()
    limb.write_plate(args.outdir, 'plate1', limb.svg_page(background(), build()))


if __name__ == '__main__':
    main()
