"""Find transverse depth crossings between the hat and other projected triangles."""
from collections import Counter
from scripts.vector_visibility import bbox, overlaps, depth_plane, _clip_halfspace
from source.full import figure, assemble_full


def intersect(a, b, plane):
    poly = list(a)
    for i in range(3):
        p, q, r = b[i], b[(i+1)%3], b[(i+2)%3]
        def side(v):
            return (q[0]-p[0])*(v[1]-p[1]) - (q[1]-p[1])*(v[0]-p[0])
        poly = _clip_halfspace(poly, side, side(r) >= 0, 0)
        if not poly:
            return False
    x, y, c = plane
    gaps = [w-x*u-y*v-c for u,v,w in poly]
    return min(gaps) < -1e-7 and max(gaps) > 1e-7


def conflicts(scene):
    hats, rest = [], []
    for tri, _, name in assemble_full.scene_faces(scene):
        plane = depth_plane(tri)
        if plane is None:
            continue
        record = tri, name, bbox(tri), plane, min(p[2] for p in tri), max(p[2] for p in tri)
        (hats if name.startswith("A-hat-") else rest).append(record)
    hits = Counter()
    for i, (tri, name, box, _, lo, hi) in enumerate(hats):
        for group in (rest, hats[:i]):
            for other, owner, bounds, plane, bottom, top in group:
                if name == owner or hi < bottom or lo > top or not overlaps(box, bounds):
                    continue
                if intersect(tri, other, plane):
                    hits[name, owner] += 1
    return hits


if __name__ == "__main__":
    print(conflicts(figure.build()))
