"""Swatches. One cool whitewashed room, warm oak, a slate apron over a chambray shirt, and one
mustard seam as the only saturated note.

Each entry is one mid-value hex; the cel code derives the shade and light cells from it, so a
material is one decision and not three. Deliberately chosen so the picture has three readable value
levels (floor dark, apron mid, shirt light) — a drawing needs its masses separated by value before
any line work can help.
"""

SKIN = ("#b98371", "#d3a189", "#f2ccb0")
HAIR = ("#23242b", "#31323b", "#4b4d58")
LIPS = ("#a8565a", "#bd6f6c", "#d38a83")
APRON = ("#2f4850", "#4a6b72", "#7ba3a6")      # slate teal: the figure's mid value
SHIRT = ("#93a2ad", "#b4c0c9", "#d8e2e8")      # chambray: the light mass
COLLAR = ("#5e6a76", "#7d8b99", "#9faebb")
SOCKS = ("#2a2a32", "#3a3a44", "#52525e")      # dark hosiery: the darkest body mass
# The apron's hem: a navy band, the one cold dark blue in the picture. It exists because the lap's
# front edge needs a value of its own — every version of that edge drawn in the apron's own colour
# merged with the thigh under it and the lap stopped being a mass (builds c39-c49).
NAVY = ("#1f2a44", "#2c3b5c", "#43587e")
SHOE = ("#2b2320", "#3a302a", "#51443b")
FLOOR = ("#8b6448", "#a97c5c", "#c4956f")      # warm oak, the picture's warmest field
FLOOR_DARK = ("#63452f", "#7d5840", "#9a7052")
WALL = ("#b6c3c0", "#c8d4d0", "#dde7e2")       # whitewash
WOOD = ("#5f4532", "#7d5c40", "#9a7552")       # stool and machine top
# Iron is the machine's own value: darker than every cloth and lighter than the hair, so the
# machine reads as an object and the head reads as hair and not as part of the machine.
IRON = ("#2b333a", "#3c464f", "#59666f")
BRASS = ("#7a5a20", "#a8812f", "#d2ae55")
SEAM = ("#a67d13", "#c69c26", "#e0bf5c")
NEEDLE = ("#767c84", "#9fa6ae", "#d3d9de")
# The thread is the one line in the picture that must survive at 1:1: pale ivory, so it separates
# from the skin of her hands, the grey cloth and the dark machine all at once.
THREAD = ("#cfc0a2", "#e8dcc0", "#f7efdc")
SHADOW = ("#4d3c33", "#5d4a3f", "#6f5a4c")
RIM = ("#c3ccd2", "#dbe3e7", "#eef3f5")
