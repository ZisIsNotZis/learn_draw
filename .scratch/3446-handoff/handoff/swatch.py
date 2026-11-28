"""Swatches. The value rule (carried from the published slice, which carried it from the doorway):

  * the BEAM is the lightest field inside the room, because it is the thing being handed over and
    two people around one mass are unreadable until the mass is separated from both of them;
  * the two people are keyed dark at neighbouring values, so neither is a light mass and the eye
    sorts them as a pair working on the pale thing rather than as two figures in a scene;
  * the shelves, the trestle and the wall are a third mid value, so the beam sits AGAINST them;
  * the floor is the darkest plane, so every foot has a line to stand on.

One mid hex per material; `cel` derives the shade cell from it, so a material is one decision. This
frame needs three "greens/greys" that stay distinct: the wall must not read as a shelf board, and
the trestle must not read as a shelf end. They are 12+ units apart on purpose.
"""

WALL = "#6a6a62"          # back wall: the mid value everything else is judged against
WALL_DARK = "#585850"     # the wall under the shelves' own shadow
FLOOR = "#38352f"         # darkest plane, so the feet stand on a line
FLOOR_FRONT = "#2e2b26"

TIMBER = "#8a7a5e"        # the shelves' boards: warm, mid
TIMBER_END = "#6f6249"    # a board's front end: the face that stops on SHELF_FRONT_X
TIMBER_DARK = "#5b5139"
BEAM_LIGHT = "#e0d6bc"    # the beam's near face: the picture's lightest field
BEAM_SIDE = "#bcae8c"     # the beam's side band below the face (its depth)
BEAM_END = "#a89873"      # the far end's cut face
BEAM_LINE = "#9c8b66"

TRESTLE = "#4a4740"       # the trestle: darker than the shelf boards, lighter than the floor
TRESTLE_SADDLE = "#6e6a5f"

COAT_A = "#3f4a52"        # the carrier: slate, read from behind
COAT_A_SH = "#343d44"
TROUSER_A = "#33322f"
COAT_B = "#4f4436"        # the receiver: brown, a neighbouring value, not a second light mass
COAT_B_SH = "#443a2e"
TROUSER_B = "#3b332b"
SKIN = "#a1734f"
SKIN_SH = "#8b6144"
BOOT = "#211f1c"
