"""Check transverse crossings and report projected contact between named parts."""
import sys
from pathlib import Path
from collections import defaultdict
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "2026-12-16-hat"))
from crossings import intersect, overlaps, bbox, depth_plane
from source.full import figure, assemble_full

parts = defaultdict(list)
for tri, _, name in assemble_full.scene_faces(figure.build()):
    plane = depth_plane(tri)
    if plane:
        parts[name].append((tri,bbox(tri),plane))

def pairs(a,b):
    for tri,box,_ in parts[a]:
        for other,bounds,plane in parts[b]:
            if overlaps(box,bounds):
                yield tri,other,plane

for a in parts:
    if a.startswith("A-hair-"):
        for b in parts:
            if a != b:
                assert not any(intersect(*p) for p in pairs(a,b)), (a,b)

print("No transverse hair crossings")
for a,b in (("A-face","A-neck"),("A-face","A-visible-neck-skin"),
            ("A-neck","A-visible-neck-skin"),("A-arm","A-right-cuff"),
            ("A-far-arm","A-left-cuff"),("A-arm","A-hand"),
            ("A-hand","A-thumb"), *(("A-hand",f"A-finger-{i}") for i in range(1,5))):
    assert a in parts and b in parts
    # A positive result establishes projected overlap only.
    from scripts.vector_visibility import _clip_halfspace
    area = 0
    for tri,other,_ in pairs(a,b):
        poly = list(tri)
        for i,p in enumerate(other):
            q,r = other[(i+1)%3],other[(i+2)%3]
            def side(v):
                return (q[0]-p[0])*(v[1]-p[1])-(q[1]-p[1])*(v[0]-p[0])
            poly = _clip_halfspace(poly,side,side(r)>=0,0)
            if not poly:
                break
        area += abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(poly,poly[1:]+poly[:1])))/2
    print(a,b,round(area,2))
