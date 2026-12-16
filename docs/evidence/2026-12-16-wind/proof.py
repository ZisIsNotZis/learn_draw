"""Test the new fork instead of the old lock's midpoint contact."""
from source.full import figure,assemble_full
from source.parts.frames import face_normal_z
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-hat"))
from crossings import bbox,overlaps,intersect,depth_plane

scene = figure.build()
parts = scene["parts"]
def rows(label):
    return parts["A-hair-"+label].grid
wave = rows("streamer")
assert wave[0] == rows("fall-left")[-1]+rows("fall-left-shade")[-1][1:]
assert wave[-1][1:] == rows("wisp")[0]
assert wave[-1][:2] == rows("loop")[0]
for name,part in parts.items():
    if not name.startswith("A-hair-") or name in ("A-hair-back","A-hair-bangs"):
        continue
    if name.endswith("-shade"):
        assert [r[0] for r in part.grid] == [r[-1] for r in parts[name[:-6]].grid]
    for i,(u,v) in enumerate(zip(part.grid,part.grid[1:])):
        for a,b,c,d in zip(u,u[1:],v,v[1:]):
            for p,q,r in ((a,b,c),(c,b,d),(a,b,d),(a,d,c)):
                assert face_normal_z(p,q,r)>0,(name,i,p,q,r)
print("orientation and shared sections OK")
bounds = [(tri,name,bbox(tri),depth_plane(tri),min(p[2] for p in tri),max(p[2] for p in tri))
          for tri,_,name in assemble_full.scene_faces(scene)]
for tri,name,box,_,lo,hi in bounds:
    if name.startswith("A-hair-"):
        for other,owner,rect,plane,l,h in bounds:
            if name!=owner and h>=lo and l<=hi and plane and overlaps(box,rect):
                assert not intersect(tri,other,plane),(name,owner)
print("no transverse hair crossings")
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import crosses, edges
# Walk the entire free boundary including the valley between the two tips.
fan = [a+b[1:] for a,b in zip(rows("fall-left"),rows("fall-left-shade"))]
whole = fan+list(wave[1:])
low, high = rows("loop"),rows("wisp")
ring = ([r[0] for r in whole]+[r[0] for r in low[1:]]+
        [r[-1] for r in low[::-1]]+[r[0] for r in high[1:]]+
        [r[-1] for r in high[::-1]]+[r[-1] for r in whole[-2::-1]])
outline = [figure.Point(x,y) for x,y,z in ring]
collisions = [(a,b) for a,b in combinations(edges(outline),2) if crosses(a,b)]
print("boundary crossings",len(collisions),collisions[:2])
assert not collisions
