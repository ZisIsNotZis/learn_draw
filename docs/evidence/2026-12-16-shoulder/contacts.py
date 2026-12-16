"""Compare true seat distances and test all triangles against the sleeve assembly."""
from collections import Counter
from math import dist
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-hat"))
from crossings import bbox, overlaps, intersect, depth_plane
from source.full import figure, assemble_full

scene = figure.build()
parts = scene["parts"]
shirt = parts["A-bodice-upper"]
for side,anchor,col in (("left","left_seat",0),("right","shoulder_left",-1)):
    cap = parts["A-"+side+"-sleeve"]
    point = cap.frame.support().local_to_world(cap.anchors["seat"].point)
    if hasattr(shirt,"grid"):
        match = shirt.grid[0][col]
        assert dist(point,match)<1e-8
    else:
        match = shirt.frame.support().local_to_world(shirt.anchors[anchor].point)
    print(side,dist(point,match))
bounds = [(tri,name,bbox(tri),depth_plane(tri),min(p[2] for p in tri),max(p[2] for p in tri))
          for tri,_,name in assemble_full.scene_faces(scene)]
hits = Counter()
for tri,name,box,_,low,high in bounds:
    if name.endswith(("-sleeve","-cuff")) or name==shirt.name:
        for other,owner,rect,plane,lo,hi in bounds:
            if owner!=name and lo<=high and low<=hi and plane and overlaps(box,rect):
                if intersect(tri,other,plane):
                    hits[name,owner]+=1
print(hits)
if hasattr(shirt,"grid"):
    assert not hits
    for tri,_,_ in shirt.faces():
        a,b,c = tri
        assert (b[0]-a[0])*(c[1]-a[1]) > (b[1]-a[1])*(c[0]-a[0])
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
    from containment import inside
    assert all(inside(parts["A-waist-band"].outline,figure.Point(x,y))
               for x,y,z in shirt.grid[-1])
    print("upright blouse and hem seated under belt")
