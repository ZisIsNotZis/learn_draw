"""A small plane for the grip study: the SCENE's resolution, a crop-sized sheet.

The study exists to answer a question the whole 640x700 frame cannot answer cheaply: at 2.6 px/cm
— the scale the shipped picture is drawn at, where a hand is 34 px across — which cues available to
this flat-shaded style make a reader see that the hand HOLDS the load and that the load is HEAVY.
Drawing the study at a friendlier scale would answer a question nobody asked, because the answer
would not survive being moved back into the scene.

Same SCALE, same palette, same depth rule as `.scratch/3369-haul`. The window is 131 x 115 cm.
"""
PAPER_W, PAPER_H = 360, 300
SCALE = 2.6
ORIGIN = (14.0, 288.0)          # paper position of world (0, 0)


def paper(x, y):
    return (ORIGIN[0] + x * SCALE, ORIGIN[1] - y * SCALE)


# ---- the load: one straight run of slab, seen slightly from above -------------------------------
# Straight on purpose. The scene's sag is a separate variable and is already carried by
# world.slab_spine/SAG; a crop that also curves would not tell a reader which cue did the work.
AXIS0 = (2.0, 92.0)
AXIS1 = (108.0, 62.0)
HALF = 11.6                      # nominal half-width, cm: 30 px, so the face is 60 px across
BAND_C = 4.2                     # the side face below the lower edge, cm (11 px at 2.6 px/cm)
AG = 56.0                        # the grip station, cm along the axis from AXIS0

# depth, cm, larger is nearer the reader. Same order as the scene's D; different numbers only
# because this crop has fewer things in it.
D = dict(band=19.4, face=20.0, stripe=20.15, contact=20.4, fold=20.3,
         torso=22.0, shoulder=22.2, sleeve=24.0, cuff=24.2,
         hand=26.0, knuckles=26.15, finger=26.3, thumb=26.4, nail=26.6, seam=26.7)
