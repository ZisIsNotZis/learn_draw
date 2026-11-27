"""Insert parts_load.shadow() before anchors(). Kept as a file because the replacement text contains
regex metacharacters (parentheses, brackets) that make an inline pattern fragile.
"""
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "haul" / "parts_load.py"
src = P.read_text(encoding="utf8")

BODY = '''def shadow(cel):
    """The load's cast shadow on the wall behind it and on the flight below it.

    Why this is the cue to add, and why it is not the cue the fragment tried. Nine revisions drew
    no cast shadow anywhere in this frame: the slab hangs over a flight of steps and throws nothing,
    so it reads as a decal laid on the wall rather than as a mass supported at two points. Every
    blind reader of r6-r9 said some form of "it does not look heavy", and the measured cause is that
    the picture contains no evidence of the load's mass acting on anything.

    A cast shadow is the one such cue this frame can actually show. The fragment's two attempts (a
    dent in the contour at the grip, a shadow under the hand) both failed for the SAME structural
    reason: they put the evidence exactly where the hand already is, so the thing that was supposed
    to prove contact was the thing hiding it. The fragment's dent is covered by the palm; its
    contact shadow lands under the carrier's own forearm and measured 0 exact-tone pixels in the
    render on both v7 and v8. A shadow on the WALL is at neither grip and is occluded by nothing,
    so it is the first weight cue available here that a reader can actually see.

    Geometry, not taste: the shadow is the load's own capsule translated in PAPER pixels, and the
    direction is MEASURED off the shipped frame rather than asserted. Two independent probes say the
    light comes from above: every shade cell of the load sits BELOW its lit face (column dumps at
    x=250: face ends y=318, its shade cell runs y=338-360), and the handrail's lit top edge sits
    ABOVE its own body (x=340: lit top at y=406, body from y=410). So the shadow falls DOWN the
    paper. The horizontal component is the frame's own value bias (the wall is uniformly lit, so
    there is no left/right evidence); a few px to the right only keeps the band clear of the slab's
    own outline, which is what makes it readable as a separate band at all.

    Two pieces at two depths, because a shadow belongs to the surface it falls on: one on the wall,
    one on the flight's faces. Both are derived from `slab_spine`, so a shadow cannot drift away
    from the slab the way a re-typed copy would; if the load moves, its shadow moves with it.
    """
    line, _half = spine()
    widths = [W.half_width(i / (len(line) - 1)) for i in range(len(line))]

    def shift(p):
        """A world point moved by (dx, dy) PAPER pixels. piece() takes world points and paper()
        maps world -> paper, so the offset has to be applied in paper space and inverted back."""
        px, py = W.paper(*p)
        return ((px + SHADOW_DX - W.ORIGIN[0]) / W.SCALE,
                (W.ORIGIN[1] - (py + SHADOW_DY)) / W.SCALE)

    moved = [shift(p) for p in line]
    outline = taper(moved, [w * 1.03 for w in widths], 1.0, 1.0)
    cel.piece("load-shadow-wall", outline, W.D["wall"] + 0.10, shade(P.WALL, 0.90), ink=None)
    cel.piece("load-shadow-stair", outline, W.D["tread"] + 0.25,
              shade(P.STAIR_TREAD, 0.74), ink=None)


'''

CONST = '''# The load's cast shadow, in PAPER pixels: down and to the right, which is away from the frame's
# own light (`cel.LIGHT_XY` is up-left, so every shade cell already falls down-right). One number
# pair, used only by `shadow()`, and named here so the direction can be argued with in one place.
# 11 / 17 px is ~4 / 6.5 cm at this scale: far enough that the shadow clears the slab's own
# silhouette and is visible as a distinct band, close enough that it still reads as the same object's
# shadow and not as a second slab.
SHADOW_DX, SHADOW_DY = 11.0, 17.0

'''

anchor = "def anchors():\n"
assert anchor in src, "anchors() not found"
assert "def shadow(cel):" not in src, "shadow() already present"
src = src.replace(anchor, BODY + anchor, 1)

# put the constants next to the other module-level geometry
marker = 'SIDE_DROP_C = SIDE_PX / W.SCALE'
assert marker in src, "SIDE_DROP_C not found"
idx = src.index(marker)
end = src.index("\n", idx) + 1
src = src[:end] + CONST + src[end:]

P.write_text(src, encoding="utf8")
print("inserted shadow() and its constants;", len(src), "bytes")
