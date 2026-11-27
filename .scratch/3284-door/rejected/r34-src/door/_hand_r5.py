    # R5: the open hand as a CUPPED PALM-UP, held in the clear air of the gap between the two
    # figures. Three attempts, three failures, all recorded because the failures are the evidence:
    #   R2 fingers up, palm to the viewer  -> both cold readers: "stop", or a wave.
    #   R4 edge-on, fingers reaching left -> fingertips land on the leaf's bright edge and the
    #                                      hand reads as *holding the door*, i.e. the opposite.
    # The gesture that survives is the one a person makes when they mean it: arm low, hand in the
    # empty space between the bodies (not on the door), palm turned up, fingers curling up-left
    # as if the hand were a shallow bowl. Nothing can be gripped by it and nothing is halted by
    # it. It is the only hand shape whose meaning is *offering* rather than *stopping* or *holding*.
    gx, gy = give
    cel.piece("a-hand", smooth([(gx + 4.4, gy - 2.4), (gx + 4.8, gy + 1.6),
                                (gx + 1.2, gy + 3.0), (gx - 2.6, gy + 2.4),
                                (gx - 3.2, gy - 0.6), (gx + 0.4, gy - 2.6)], 3),
              W.D["a_hand_near"], P.SKIN_A, ink=ink(P.SKIN_A))
    # the thumb stands up from the palm's near edge: up, not out, so it never reads as a grip
    cel.piece("a-thumb", smooth([(gx + 3.4, gy + 1.2), (gx + 3.0, gy + 4.6),
                                 (gx + 1.6, gy + 4.8), (gx + 1.4, gy + 1.8)], 3),
              W.D["a_hand_near"] + 0.3, shade(P.SKIN_A, 1.08), ink=ink(P.SKIN_A))
    # four fingers curling up and to the left off the palm's far edge: a bowl, not a sign
    for i, (dy, dx, up) in enumerate(((-1.6, -3.4, 2.0), (-0.4, -3.9, 2.6),
                                      (1.0, -3.6, 2.2), (2.2, -2.8, 1.5))):
        cel.piece(f"a-finger-{i}", smooth(taper([(gx - 2.4, gy + dy),
                                                 (gx - 2.4 + dx, gy + dy + up)],
                                                [0.72, 0.58]), 2),
                  W.D["a_hand_near"] + 0.15, P.SKIN_A, ink=ink(P.SKIN_A))
