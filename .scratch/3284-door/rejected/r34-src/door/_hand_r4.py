    # R4: the open hand, IN PROFILE, fingers pointing left into the opening along B's path.
    # Both cold readers failed on the same thing: with the palm facing the picture plane and the
    # fingers up, the gesture reads as "stop" (a traffic palm) or a wave — on both frames,
    # independently. A palm turned to the viewer is the universal *halt* sign, so the picture said
    # stop while the brief says "after you". What cannot be misread as stop is what a person
    # actually does: arm low, palm edge-on, fingers extended across the gap in the direction they
    # are inviting the other person to walk. So the hand is a horizontal wedge, wrist at the
    # right, knuckles at the left, thumb on top: 9 cm wrist to fingertip, held at hip height in
    # clear air between A's body and the leaf.
    gx, gy = give
    cel.piece("a-hand", smooth([(gx + 3.0, gy - 1.9), (gx + 0.6, gy + 2.2),
                                (gx - 3.4, gy + 2.0), (gx - 3.8, gy - 0.6),
                                (gx - 0.4, gy - 1.6), (gx + 2.8, gy - 1.4)], 3),
              W.D["a_hand_near"], P.SKIN_A, ink=ink(P.SKIN_A))
    # the thumb rides on top of the palm's back: without it the wedge is a paddle
    cel.piece("a-thumb", smooth([(gx + 1.6, gy + 1.4), (gx - 0.4, gy + 4.0),
                                 (gx - 2.0, gy + 3.6), (gx - 1.4, gy + 1.2)], 3),
              W.D["a_hand_near"] + 0.3, shade(P.SKIN_A, 1.08), ink=ink(P.SKIN_A))
    # four fingers extended to the left, fanned a little: the splay is what says *open*
    for i, (dy, tx, ty) in enumerate(((-1.5, -8.6, -2.6), (-0.3, -9.2, -0.4),
                                      (0.9, -8.8, 1.6), (1.9, -7.6, 3.4))):
        cel.piece(f"a-finger-{i}", smooth(taper([(gx - 3.2, gy + dy), (gx + tx, gy + ty)],
                                                [0.70, 0.58]), 2),
                  W.D["a_hand_near"] + 0.15, P.SKIN_A, ink=ink(P.SKIN_A))
