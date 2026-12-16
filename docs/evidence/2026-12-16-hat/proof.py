"""A closed revolved brim shares all rings, including the crown's seat."""
from source.full import figure as f, hat

L = f.LAYOUT
colors = f.BRIM_TEAL, f.HAT_NAVY, f.HAT_CROWN, f.PUFF_PINK, f.HAT_UNDER
for change in (-5, 0, 5):
    pieces, marks = hat.build(L["hat_center"], L["hat_radius"], L["hat_roll"]+change,
                              L["hat_tilt"]-change, f.HEIGHT, colors)
    def grid(name):
        return pieces["A-hat-"+name].grid
    rings = [grid(k) for k in ("brim-under", "binding", "brim-top", "band")]
    for a, b in zip(rings, rings[1:]+rings[:1]):
        assert a[-1] == b[0]
        assert all(row[0] == row[-1] for row in a)
    assert grid("crown")[0] == grid("brim-top")[-1]
    for key in ("puff-top", "puff-right"):
        root = grid(key)[0]
        assert len(set(root)) == 1 and any(root[0] in ring for ring in grid("crown"))
    for _, owner, _, mark, _ in marks:
        assert mark in pieces[owner].grid
    if not change:
        points = [pt for part in pieces.values() for row in part.grid for pt in row]
        margin = f.HEIGHT - max(y for x,y,z in points)
        print("top margin", margin)
        assert margin > 0 and max(x for x,y,z in points) > f.WIDTH

from crossings import conflicts
from source.parts.frames import face_normal_z

scene = f.build()
parts = scene["parts"]
opening = parts["A-hat-brim-under"].grid[0]
hair = parts["A-hair-back"]
assert all(root in opening for root in hair.grid[0])
assert min(face_normal_z(*tri) for tri, _, _ in hair.faces()) > 0
hits = conflicts(scene)
print(hits)
assert not hits
