    # R3: the folded chair, now a CLOSED mass. R2 drew it as an outline over the bright opening,
    # so every gap between the rails showed B's dark coat through it and both cold readers called
    # it a window sash or an empty frame. The fix is value, not shape: an opaque seat plane, an
    # opaque back plane behind it, and the legs standing in front. The only bright field left
    # inside the silhouette is two narrow triangles where a real fold is open to the air.
    x0, x1 = W.CH_BACK_X - 1.2, W.CH_FRONT_X + 1.2
    y = W.CH_RAIL_Y
    hinge_y = W.CH_LEG_Y + 2.0
    splay_out = 3.4
    foot_l, foot_r = x0 - splay_out, x1 + splay_out
    # the seat: one plane from the top rail down to the hinge, slightly narrower than the rail
    cel.piece("chair-seat", sharp([(x0 + 0.2, y - 1.4), (x1 - 0.2, y - 1.4),
                                   (x1 - 0.8, hinge_y + 1.0), (x0 + 0.8, hinge_y + 1.0)]),
              W.D["chair_seat_r2"], shade(P.CHAIR_LIGHT, 0.98), ink=ink(P.CHAIR))
    # the seat's own fold line: one darker band down its middle, so the plane is cloth on a frame
    cel.piece("chair-seat-fold", sharp([((x0 + x1) / 2 - 0.5, y - 1.2),
                                        ((x0 + x1) / 2 + 0.3, y - 1.2),
                                        ((x0 + x1) / 2 + 0.3, hinge_y + 0.9),
                                        ((x0 + x1) / 2 - 0.5, hinge_y + 0.9)]),
              W.D["chair_seat_r2"] + 0.3, shade(P.CHAIR, 0.80), ink=None)
    # the two open triangles of the fold, the only see-through parts, at the foot of the plane
    for i, (ax, bx) in enumerate(((x0 + 1.2, x0 + 4.6), (x1 - 4.6, x1 - 1.2))):
        cel.piece(f"chair-fold-gap-{i}", sharp([(ax, hinge_y - 0.2), (bx, hinge_y - 0.2),
                                                ((ax + bx) / 2, hinge_y - 5.2)]),
                  W.D["chair"] - 0.4, P.OUTSIDE, ink=None)
    # the top rail: the one bar both hands close on, so it is the brightest wood in the object
    cel.piece("chair-top-rail", sharp([(x0, y + 1.8), (x1, y + 1.8), (x1, y - 1.6),
                                       (x0, y - 1.6)]), W.D["chair_rail_r2"],
              P.CHAIR_LIGHT, ink=ink(P.CHAIR))
    # the legs: two splayed pairs in front of the seat, running past the hinge to the small feet
    for i, fx in enumerate((foot_l + 0.6, foot_r - 2.6)):
        cel.piece(f"chair-leg-{i}", sharp([(fx + 0.5, hinge_y + 1.2), (fx + 2.3, hinge_y + 1.2),
                                           (fx + 2.1, hinge_y - 0.6), (fx + 0.3, hinge_y - 0.6)]),
                  W.D["chair_leg_r2"] + 0.3, shade(P.CHAIR, 0.86), ink=ink(P.CHAIR))
    for i, (x, fx) in enumerate(((x0 + 1.6, foot_l + 0.8), (x1 - 1.6, foot_r - 1.0))):
        cel.piece(f"chair-stile-{i}", sharp([(x, y - 1.2), (x + 1.8, y - 1.2),
                                              (fx + 1.8, hinge_y + 0.4), (fx, hinge_y + 0.4)]),
                  W.D["chair_leg_r2"] + 0.5, P.CHAIR_LIGHT, ink=ink(P.CHAIR))
