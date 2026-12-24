"""Verify a laminated ribbon, including insertions at the actual collar."""
import math
from source.full import figure as f, ribbon as r


def check(left, right):
    cloth, lines, cuts = r.build(left, right, f.HEIGHT, f.BOW_MAGENTA, f.BOW_DARK, f.BOW_DARK)
    rows = cloth.grid
    assert len(rows) == 1 + (len(cuts)-1)*r.STEPS
    for row in rows:
        assert len({p[2] for p in row}) == 1
    # Each triangle strip occupies a distinct open depth interval. Within one
    # such strip, every projected cross-edge advances along one common axis.
    # A constant-z slice interpolates those edges (the split triangles shorten
    # them). It is strictly monotone, hence cannot cross itself.
    for a, b in zip(rows, rows[1:]):
        assert a[0][2] < b[0][2]
        axis = tuple(q-p for p, q in zip(a[0][:2], a[-1][:2]))
        for row in (a, b):
            for p, q in zip(row, row[1:]):
                assert sum(v*(y-x) for v,x,y in zip(axis,p,q)) > 0
    assert cloth.anchors["knot"][0] == rows[cuts["knot"]][r.HALF_COLS]
    for name, owner, _, line, _ in lines:
        assert owner == cloth.name
        if name.startswith("A-bow-gather-"):
            wing, edge = name.split("-")[-2:]
            end = cuts[wing]+r.STEPS
            col = r.HALF_COLS+(1 if edge=="high" else -1)
            if hasattr(r, "gather"):
                # Both endpoints of each segment must share a supporting
                # triangle on this return, including diagonal crossings.
                import numpy as np
                span = 2*(len(rows[0])-1)
                faces = cloth.faces()[(end-r.STEPS)*span:end*span]
                def inside(tri, point):
                    a,b,c = np.asarray(tri)
                    uv = np.column_stack((b-a,c-a))
                    u,v = np.linalg.lstsq(uv,point-a,rcond=None)[0]
                    return (min(u,v,1-u-v)>-1e-8 and
                            math.dist(point,a+uv@[u,v])<1e-9)
                assert line[0] == rows[end][r.HALF_COLS]
                assert line[-1] in [row[col] for row in rows[end-r.STEPS:end]]
                for a,b in zip(line,line[1:]):
                    assert any(inside(t,a) and inside(t,b) for t,_,_ in faces)
                continue
            assert 2 <= len(line) <= r.STEPS
            assert line == tuple(row[col] for row in rows[end+1-len(line):end+1])
        else:
            assert line in rows or line in tuple(zip(*rows))
    return rows


leaves = [f.LAYOUT["collar_" + side] for side in ("left", "right")]
baseline = check(*leaves)
for scale in (.85, 1.15):
    moved = [[(x*scale+12, y*scale-7) for x,y in leaf] for leaf in leaves]
    for a, b in zip(baseline, check(*moved), strict=True):
        for (x,y,z), p in zip(a,b,strict=True):
            assert math.dist((x*scale+12, f.HEIGHT-(f.HEIGHT-y)*scale+7, z), p) < 1e-8

values = tuple(v for name,v in r.sections())
h = 1e-6
for i in range(1,len(values)-1):
    join = r.profile(values,i,0.)
    assert join == r.profile(values,i-1,1.)
    before = r.profile(values,i-1,1-h)
    after = r.profile(values,i,h)
    assert max(abs(x+y-2*z)/h for x,y,z in zip(before,after,join)) < 2e-5
print("seams, depth slices, ink registration and two collar transformations passed")

# Clip each ribbon triangle to projected collar triangles. Since both depths
# are affine, their extrema on the overlap occur at its vertices.
from scripts.vector_visibility import bbox, overlaps, _clip_halfspace
from source.full import assemble_full

scene = f.build()
parts = scene["parts"]
tie = parts[r.OWNER]
pin = tie.anchors["pin"][0]
for name in ("A-collar-left", "A-collar-right"):
    leaf = parts[name]
    assert math.dist(leaf.frame.support().local_to_world(leaf.outline[-1]), pin) < 1e-9
    gaps = []
    for face, _, owner in assemble_full.scene_faces(scene):
        if owner != name:
            continue
        box = bbox(face)
        for tri, _, _ in tie.faces():
            if not overlaps(box, bbox(tri)):
                continue
            poly = list(tri)
            for a, b, c in ((face[i], face[(i+1)%3], face[(i+2)%3]) for i in range(3)):
                def side(p):
                    return (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])
                poly = _clip_halfspace(poly, side, side(c) >= 0, 0)
            gaps.extend(z - leaf.frame.depth_at_plane(f.Point(x,y)) for x,y,z in poly)
    print(name, len(gaps), min(gaps, default=None))
    assert gaps and min(gaps) >= -1e-8

# Distinguish an actual seam from a tie merely following the collar's bbox.
from unittest.mock import patch
for scale in (.85, 1.15):
    with patch.object(f, "TORSO_SCALE", scale):
        moved = f.build()["parts"]
        actual = moved[r.OWNER].anchors["pin"][0]
        for key in ("A-collar-left", "A-collar-right"):
            leaf = moved[key]
            assert math.dist(leaf.frame.support().local_to_world(leaf.outline[-1]), actual) < 1e-9

assert all(getattr(obj, "name", None) == key for key, obj in parts.items())
bang = f.fringe(f.LAYOUT['bangs_anchors'], teeth=f.LAYOUT['bang_teeth'],
                depth=f.LAYOUT['bang_depth'])
if 'A-hair-temple' in parts:
    bang, temple = bang
    assert parts['A-hair-temple'].outline == temple
assert parts['A-hair-bangs'].outline == bang
