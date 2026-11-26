"""Plate 2 of #3279 — "The ledge": one seated figure reaching for a ledger on a side
ledge. The transfer comparison for plate 1.

Same `limb.py` builder, same camera, same depth engine, same ramps. Nothing here is
copied from plate 1: the subject differs (seated, one small object, no second figure)
and the joint chain is solved from these joints' own numbers, printed below so the
reuse is measured rather than asserted.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # so a bare `python plate2.py` finds its sibling builder
import limb  # noqa: E402
from limb import Mesh, lerp

FLOOR_Y = 0
SEAT_TOP = 96
SEAT = (0, 26)
# The ledge is on the figure's far side, low enough for a seated reach to land on it.
LEDGE = (58, 8, 24)
# Desk height, as a relation of the seat: a seated shoulder is SEAT_TOP+62, a real desk is
# about that minus 32. At the earlier 112 (only 16 above the seat) the surface was at hip
# height, so the forearm hung almost vertical and the hand passed *by* the book.
LEDGE_TOP = SEAT_TOP+30
# The open ledger, every number a relation of the ledge's. It is a real V: see ledge()
# for why the valley must splay across u and cannot splay into depth.
BOOK_U0, BOOK_U1 = LEDGE[0]-25, LEDGE[0]+25   # 33..83: the two open leaves, left and right
BOOK_V0, BOOK_V1 = LEDGE[2]-20, LEDGE[2]+20   # 4..44: the leaves' extent into depth
BOOK_SPINE_U = LEDGE[0]                       # 58: the gutter, between the leaves
BOOK_BASE = LEDGE_TOP+1                       # 127: the leaves start on the cover board
BOOK_SPINE_TOP = BOOK_BASE+4                  # 131: the gutter is the low point
BOOK_EDGE_TOP = BOOK_SPINE_TOP+14             # 145: the open edges, thick with leaves
# Each leaf is 24 units wide (~18 px of screen x) and the V is 14 deep (~14 px of screen y):
# at the first size (17 wide, 10 deep) the whole book was ~25 px across and the forearm
# covered most of it, so no V survived at 1:1. The sizes are what the ledge footprint and
# the seat-to-shoulder height allow, not free parameters.


# Written entries on the open leaf: one bar per line as (start, end, gap) fractions of the
# ruled width; gap is where the bar breaks into two words (None = one unbroken bar). The
# table is fixed because the rebuild must be byte-identical.
WRITING = ((.02, .78, .34),
           (.02, .96, None),
           (.02, .68, .58),
           (.02, .88, .22))


def ledger_top(u):
    """Height of the visible upper face at u, on either leaf: the gutter is the low point
    and both open edges are high. The hand, the ink and the pen all use this, so none of
    them can end up beside the book, under it, or sunk through it."""
    half = (BOOK_U1 - BOOK_SPINE_U) if u >= BOOK_SPINE_U else (BOOK_SPINE_U - BOOK_U0)
    t = abs(u - BOOK_SPINE_U)/half
    return BOOK_SPINE_TOP + t*(BOOK_EDGE_TOP - BOOK_SPINE_TOP)
# Seated joints: hip on the seat, knee forward and up, ankle down under the knee.
HIP = (SEAT[0], SEAT_TOP + 12, SEAT[1] - 4)
SHOULDER = (SEAT[0] + 3, SEAT_TOP + 62, SEAT[1] - 2)
UPPER, FORE = 46.0, 44.0


def ground(mesh):
    """One floor plane: without it a seated figure reads as floating."""
    mesh.box('floor', limb.WOOD, (-260, -6, -180), (260, 0, 220))

def seat(mesh):
    """A thin slab on two posts: the legs must stay visible below the seat.

    Feet at u -/+30 are clear of the posts; the slab is centred on the hip. This version
    restores the recorded seat because a set-back slab (v -40..-6) read as a standing
    figure on two stilts, and an independent reader had already called the recorded one
    "sitting": the change had been made against a judgment that was mine and wrong.
    """
    mesh.box('seat-slab', limb.WOOD, (SEAT[0]-30, SEAT_TOP-9, SEAT[1]-28),
             (SEAT[0]+30, SEAT_TOP, SEAT[1]+28))
    for su in (SEAT[0]-24, SEAT[0]+24):
        mesh.box(f'seat-post-{su}', limb.WOOD, (su-4, 0, SEAT[1]-22), (su+4, SEAT_TOP-9, SEAT[1]+22))
        mesh.box(f'seat-post-{su}', limb.WOOD, (su-3, 0, SEAT[1]-34), (su+3, SEAT_TOP-4, SEAT[1]-10))


def ledge(mesh):
    lu, lv = LEDGE[0], LEDGE[2]
    # The desk is wider than the book's cover on every side, so no two faces coincide: a
    # book whose boards sat exactly on the desk's edge would fight at the seam.
    mesh.box('side-ledge', limb.WOOD, (lu-32, LEDGE_TOP-7, lv-32), (lu+32, LEDGE_TOP, lv+32))
    mesh.box('ledge-leg', limb.WOOD, (lu-4, 0, lv-4), (lu+4, LEDGE_TOP-7, lv+4))
    # The ledger lies open: a real valley, not a stack of flat slabs. The earlier version
    # promised a spine in its comment but every part was an axis-aligned box, so the top
    # was flat; a reader saw "a ledge surface", and the hand was parked beyond the book's
    # depth (v 42 against a book ending at v 40), i.e. beside it. The valley must splay
    # across u: y = FLOOR - h + TILT*v, so a rise into depth gains TILT (0.30) against
    # sin(TURN)=0.67 of screen width and all but vanishes, while a rise across u maps
    # straight onto screen y and reads as a V from this camera.
    for name, su0, su1, top_side in (('left', BOOK_U0, BOOK_SPINE_U, 'lo'),
                                     ('right', BOOK_SPINE_U, BOOK_U1, 'hi')):
        h0, h1 = (BOOK_SPINE_TOP, BOOK_EDGE_TOP) if top_side == 'hi' else (BOOK_EDGE_TOP, BOOK_SPINE_TOP)
        # The leaf the hand rests on carries rules only; the open leaf carries the written
        # entries, so the palm never covers the one mark that says *accounts*.
        mesh.wedge(f'ledger-{name}', limb.PAPER,
                   (su0, BOOK_BASE, BOOK_V0), (su1, BOOK_BASE, BOOK_V1), h0, h1)
        ruled(mesh, name, su0, su1, entries=(name == 'right'))
    # A cover board under both leaves, proud of them on every edge: the V sits ON a book.
    mesh.box('ledger-cover', limb.LEDGER,
             (BOOK_U0-3, BOOK_BASE-2, BOOK_V0-3), (BOOK_U1+3, BOOK_BASE, BOOK_V1+3))
    # The board's own thickness, dark and thin, so the pale leaves sit on a bound volume
    # rather than float on the desk top.
    mesh.box('ledger-boards', limb.LEDGER,
             (BOOK_U0-1, BOOK_BASE-7, BOOK_V0-1), (BOOK_U1+1, BOOK_BASE-2, BOOK_V1+1))


def ruled(mesh, name, u0, u1, entries=False):
    """Ruled lines on the page, and on the far leaf a column of written entries.

    These are thin solids lying a hair above the page, never authored line work: the
    delivery forbids paint order, and a face genuinely above another face is resolved by
    the depth engine like everything else. Without them a pale quadrilateral is a card; with them a
    reader has the cue that says *this is a ledger being written in*. Every mark follows
    the leaf's own slope, so nothing floats off the page.
    """
    lift = .8                 # a real plane offset above the page
    inset_u = 5               # print stops short of the open edge and the gutter
    v0, v1 = BOOK_V0 + 7, BOOK_V1 - 7
    vstep = .6                # a rule's own width on the page, in world depth

    def mark(label, ua, ub, va, vb, up):
        mesh.quad(label, limb.INK,
                  ((ua, ledger_top(ua) + up, va), (ub, ledger_top(ub) + up, va),
                   (ub, ledger_top(ub) + up, vb), (ua, ledger_top(ua) + up, vb)), limb.HX)

    ua, ub = u0 + inset_u, u1 - inset_u
    if not entries:
        # Four faint rules on the leaf under the hand: print, not writing.
        for k in range(4):
            t = (k + .5)/4
            v = v0 + t*(v1 - v0)
            mark(f'{name}-rule-{k}', ua, ub, v, v + vstep, lift)
        return
    # The open leaf carries the entries. Each line is ONE long thin bar with at most one
    # gap, and the four lines have different lengths: at this size that is what separates
    # writing from hatching. Earlier attempts used several short evenly-spaced blocks and a
    # reader saw a comb. Text never sits *on* a rule here: the bar replaces it.
    for k, (fa, fb, gap) in enumerate(WRITING):
        t = (k + .5)/4
        v = v0 + t*(v1 - v0)
        x0, x1 = ua + (ub-ua)*fa, ua + (ub-ua)*fb
        if gap is None:
            mark(f'{name}-word-{k}', x0, x1, v, v + vstep*3.2, lift*1.4)
        else:
            xg = x0 + (x1-x0)*gap
            mark(f'{name}-word-{k}a', x0, xg - .6, v, v + vstep*3.2, lift*1.4)
            mark(f'{name}-word-{k}b', xg + .6, x1, v, v + vstep*3.2, lift*1.4)


def seated(mesh):
    hip = np.array(HIP, dtype=float)
    for side, su in (('near', 9), ('far', -9)):
        knee = np.array((HIP[0]+34, SEAT_TOP+8, HIP[2]+su*.7))
        ankle = np.array((HIP[0]+56, FLOOR_Y+8, HIP[2]+su*.9))
        limb.tube(mesh, f'{side}-thigh', limb.BREECHES,
                  [(hip + np.array((0, 2, su*.3)), 16, 15),
                   (lerp(hip, knee, .6), 14, 13),
                   (knee, 12, 12.5),
                   (lerp(knee, ankle, .55), 10.5, 10.5),
                   (ankle, 7.4, 7.2)])
        limb.loft(mesh, f'{side}-foot', limb.BREECHES,
                  [(ankle, 7.2, 6.8), ((ankle[0]+7, FLOOR_Y+3, ankle[2]+2), 7.4, 12.4),
                   ((ankle[0]+12, FLOOR_Y+1, ankle[2]+3), 5.6, 10.0)])
    limb.loft(mesh, 'pelvis', limb.SMOCK,
              [(hip + np.array((0, -12, 0)), 21, 14), (hip + np.array((0, 2, 1)), 24, 15),
               (hip + np.array((0, 18, 2)), 22, 14)])
    # The back inclines toward the ledge: a seated reach comes from the trunk, not the arm alone.
    torso = [hip + np.array((0, 12, 1)), hip + np.array((10, 34, 3)),
             hip + np.array((16, 54, 5)), hip + np.array((14, 68, 4))]
    limb.loft(mesh, 'torso', limb.SMOCK,
              [(torso[0], 23, 15), (torso[1], 24, 16), (torso[2], 25, 16), (torso[3], 13, 11)])
    head_base = torso[3]
    limb.loft(mesh, 'neck', limb.SKIN,
              [(head_base + np.array((0, 2, 2)), 9, 9), (head_base + np.array((3, 14, 4)), 8, 8)])
    hb = head_base + np.array((3, 12, 3))
    limb.loft(mesh, 'head', limb.SKIN,
              [(hb, 7, 9), (hb + np.array((4, 8, 10)), 10, 12),
               (hb + np.array((7, 18, 12)), 13, 14), (hb + np.array((8, 29, 10)), 12, 13),
               (hb + np.array((8, 37, 7)), 8, 8), (hb + np.array((8, 40, 6)), 1.8, 1.8)])
    return np.array(SHOULDER, dtype=float)


def reaching_arm(mesh, shoulder):
    """One arm, cosine-rule solved onto the ledger's far cover, printed as evidence."""
    # The palm lands ON the right leaf, inside the book's footprint in both u and depth, at
    # the leaf's own height there (ledger_top), so it presses the page instead of hovering
    # beside the volume. u 58 is 1 inward of the leaf's 75 edge, leaving the pad on the page.
    # The palm goes on the NEAR leaf (the one on the reader's side, u BOOK_U0..spine), with
    # the fingers running toward the gutter: that is where a hand writing on a book sits,
    # and it keeps the FAR leaf in full view, which is what makes the open book read. The
    # previous placement put the hand on the far leaf and the pad 3.5 units past its open
    # edge, so the only visible page sat left of the hand and the reader said it landed
    # beside the book.
    hu = BOOK_SPINE_U - 0.72*(BOOK_SPINE_U - BOOK_U0)   # outer third of the near leaf
    hand = np.array((hu, ledger_top(hu) + 3.2, (BOOK_V0 + BOOK_V1)/2 + 5), dtype=float)
    span = float(np.linalg.norm(hand-shoulder))
    print(f'reach: shoulder={np.round(shoulder,2)} hand={np.round(hand,2)} '
          f'span={span:.3f} bones={UPPER:.1f}+{FORE:.1f} '
          f'(slack {(UPPER+FORE-span):.3f})', flush=True)
    elbow = limb.two_bone_elbow(shoulder, hand, np.array((LEDGE[0]-6, LEDGE_TOP+30, LEDGE[2]+40)),
                                UPPER, FORE)
    print(f'reach: elbow={np.round(elbow,2)}', flush=True)
    limb.tube(mesh, 'reaching-arm', limb.SKIN,
              [(shoulder, 7.2, 7.2), (elbow, 5.4, 5.4), (hand, 3.8, 3.8)])
    # The pad presses the page: it stops before the leaf's open edge, and its sole sits on
    # the leaf's surface at the tip's own u (the surface is sloped, so a constant height
    # would sink into the book or float over it).
    tip_u = hand[0] + 6.0   # fingers point at the gutter and stop well short of it
    tip = (tip_u, ledger_top(tip_u) + .5, hand[2] + 1.2)
    limb.loft(mesh, 'reaching-hand', limb.SKIN,
              [(hand, 2.4, 4.8), ((hand+np.array(tip))/2, 2.2, 4.4), (tip, 1.6, 3.4)])
    pad_lo, pad_hi = tip_u - 2.0, tip_u + 2.0
    on_page = BOOK_U0 <= pad_lo and pad_hi <= BOOK_SPINE_U
    print(f'hand: pad u {pad_lo:.1f}..{pad_hi:.1f} on near leaf {BOOK_U0}..{BOOK_SPINE_U} '
          f'-> {"inside" if on_page else "OVERHANGS"} '
          f'sole={tip[1]:.1f} page={ledger_top(tip_u):.1f}', flush=True)
    writing_tool(mesh, hand, tip, tip_u)
    return hand


def writing_tool(mesh, hand, tip, tip_u):
    """A pen held past the fingers, its nib touching the page on the rule it writes on.

    Keeping accounts has no pose of its own: it reads from one object (a pen) whose exact
    relation to the page can be checked. So the nib is a point computed from the page's own
    height and printed, not eyeballed, and it lands on the near leaf inside the footprint.
    """
    # A pen held upright is the one silhouette that says *writing* at desk scale, so it is
    # not tucked under the fingers: the nib touches the page just past the finger tips and
    # the barrel rises clear above the hand and the book, ~30 world units (22 px) tall, on
    # the near side of the fingers in depth so the hand cannot hide it. Pale wood, because
    # a dark shaft would vanish against the sky behind it and a pale one against the page.
    nib_v = tip[2] + 3.4
    nib_u = tip_u + 2.2
    nib = np.array((nib_u, ledger_top(nib_u) + .35, nib_v), dtype=float)
    rise = np.array((4.0, 40.0, .8))
    top = nib + rise
    limb.tube(mesh, 'pen', limb.INK,
              [(top, 2.2, 2.2), (nib + rise*.66, 2.0, 2.0), (nib + rise*.2, 1.4, 1.4),
               (nib, .45, .45)])
    # A pale band just under the barrel's top: the one light accent that keeps a dark pen
    # legible where the barrel crosses the pale page instead of the sky.
    limb.tube(mesh, 'pen-band', limb.PAPER,
              [(top - rise*.12, 2.25, 2.25), (top - rise*.24, 2.05, 2.05)])
    lo, hi = nib_u - .8, nib_u + .8
    inside = BOOK_U0 <= lo and hi <= BOOK_SPINE_U and BOOK_V0 <= nib_v <= BOOK_V1
    print(f'pen: nib={np.round(nib,2)} on page at {ledger_top(nib_u):.1f} '
          f'-> u {lo:.1f}..{hi:.1f} v {nib_v:.1f} '
          f'{"on the near leaf" if inside else "OFF THE PAGE"}', flush=True)


def resting_arm(mesh, shoulder):
    """The other arm hangs onto the thigh it leans on; weight shows where it lands."""
    hip = np.array(HIP, dtype=float)
    hand = np.array((HIP[0]+30, SEAT_TOP+14, HIP[2]-10), dtype=float)
    elbow = limb.two_bone_elbow(shoulder + np.array((0, 0, -2)), hand,
                                np.array((SEAT[0]-14, SEAT_TOP+40, SEAT[1]-24)), UPPER, FORE)
    limb.tube(mesh, 'resting-arm', limb.SKIN,
              [(shoulder + np.array((0, 0, -2)), 7.4, 7.4), (elbow, 5.6, 5.6),
               (hand, 3.8, 3.8)])
    limb.loft(mesh, 'resting-hand', limb.SKIN,
              [(hand, 4.8, 2.2), (hand + np.array((7, 1, -3)), 4.6, 1.8),
               (hand + np.array((12, 2, -6)), 3.2, 1.2)])  # fingers along the thigh


def background():
    return ''.join((
        '<defs><linearGradient id="evening-air" x2="0" y2="1">'
        '<stop stop-color="#242b38"/><stop offset=".58" stop-color="#3a3f4c"/>'
        '<stop offset="1" stop-color="#55504f"/></linearGradient></defs>',
        f'<rect id="evening-air" x="0" y="0" width="{limb.FRAME_W}" '
        f'height="{limb.FRAME_H}" fill="url(#evening-air)"/>',
    ))


def build():
    mesh = Mesh()
    ground(mesh)
    seat(mesh)
    ledge(mesh)
    shoulder = seated(mesh)
    reaching_arm(mesh, shoulder)
    resting_arm(mesh, shoulder)
    return mesh


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE/'out')
    args = parser.parse_args()
    limb.write_plate(args.outdir, 'plate2', limb.svg_page(background(), build()))


if __name__ == '__main__':
    main()
