"""Swatches. This picture has ONE decisive value rule, carried over from the doorway frame where a
light wall patch fought a light coat.

The load is the only pale mass in the frame: two people carrying a thing are unreadable until the
thing is separated from both of them, and separation at this scale is value, not detail. So:

  * the mattress is the picture's lightest field inside the stairwell, whose walls are darker;
  * A and B are both keyed dark (two coats at neighbouring values, not two different garments);
  * the stairs and the wall are a third, mid value, so the load sits *against* them and not on top;
  * the street outside the stairwell is the second bright field, at a lower value than the load, so
    the brightest thing in the picture is the thing being carried.

One mid hex per material; `cel` derives the shade cell from it, so a material is one decision.
"""

SKY = "#c9d2d6"           # the street beyond the stairwell: bright, but below the load
FLAGSTONE = "#8f9591"
KERB = "#7b817d"

WALL = "#5d625c"          # the stairwell wall: the mid value everything is judged against
WALL_DARK = "#4c514c"
WALL_LIT = "#6b706a"      # the window's spill, one step up only — a bright patch here becomes a
                          # second pale mass and fights the load (the doorway's "second pier")
# R5: tread and riser were 3% apart from each other and from the wall, and the flight vanished into
# the masonry — the frame read as two people carrying a plank down a slope. A stair reads on the
# CONTRAST between the lit top and the shadowed face, so those two are now 30% apart.
STAIR_TREAD = "#7d786d"
STAIR_RISER = "#3f3d38"
STAIR_EDGE = "#a8a296"    # the tread's nosing: the one high-contrast line that says "stair"

RAIL = "#3c3a36"
WINDOW = "#3f4a4e"        # dark glass; the light comes out of it as a spill, not as a white pane

MATTRESS = "#d9d3c3"      # the load: lightest
MATTRESS_EDGE = "#b4ae9e" # the side face folding away from the reader
MATTRESS_BAND = "#bdb294" # the ticking's stripe, the one warm line on the pale slab
MATTRESS_TAG = "#8e8776"

COAT_A = "#3a4650"        # A, up the flight: slate
COAT_A_FAR = "#333e47"
HOOD_A = "#2d363e"
COAT_B = "#47392f"        # B, below: brown, a neighbouring value, not a light mass
COAT_B_FAR = "#3f332a"
HAT_B = "#5a4a3c"
SKIN = "#9a6c52"
SKIN_SH = "#8a604a"
BOOT = "#26221f"
TROUSER_A = "#3b3a38"
TROUSER_B = "#3a322c"

GRIP = "#a07356"          # the hands are drawn from SKIN; named once so a grip change is one edit
