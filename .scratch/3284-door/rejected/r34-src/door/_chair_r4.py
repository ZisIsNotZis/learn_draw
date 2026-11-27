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
