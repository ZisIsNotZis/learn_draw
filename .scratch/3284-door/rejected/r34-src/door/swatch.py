"""Swatches. The picture has two light keys on purpose: the overcast daylight outside the door is
the brightest field, the room is dim, and a person standing in the opening is a dark silhouette
against it while the person standing in the room is a light mass against the wall.

Each entry is one mid hex; the cel code derives the shade cell from it, so a material is one
decision and not three.
"""

OUTSIDE = "#d9dcd0"       # wet overcast sky: the picture's lightest field
OUTSIDE_GROUND = "#b9bcae"
RAIN = "#eef2ea"
WALL = "#39443f"          # dim whitewash: the dark field A stands against
WALL_SHADE = "#2c3531"
FLOOR = "#4b3f36"         # wet boards, dark warm
FLOOR_LIGHT = "#7b6a54"   # the doorway's spill on the boards
THRESH = "#6f6455"
JAMB = "#232a27"

COAT_B = "#2b3336"        # the entering figure: nearly all silhouette
RIM_B = "#8fa19a"
HOOD_B = "#262d2f"
SKIN_B = "#7c5c4c"
HAIR_B = "#221f20"

COAT_A = "#9aa093"        # the standing-aside figure: light against the dark wall
COAT_A_SHADE = "#7c8378"
BIB = "#6d7468"
SKIN_A = "#a8775f"
HAIR_A = "#2c2723"
TROUSER = "#4d4942"
BOOT = "#2e2a26"

CHAIR = "#6b4d33"
CHAIR_LIGHT = "#8a6440"         # folded wood: the one warm object
CHAIR_METAL = "#4a5157"
WATER = "#cfe0e4"
PUDDLE = "#93a6a8"

LEAF = "#24302a"
BRASS = "#b08c2e"
