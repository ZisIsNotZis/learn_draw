"""Check loose fronts against the entire figure and their supporting seam."""
from pathlib import Path
from math import dist
import sys
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import bbox, overlaps, depth_plane, intersect
from scripts.vector_visibility import _clip_halfspace
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from source.lines import Occluders, visible_runs_of_mark

def belt_gaps(tri,band,plane):
    # Linear depth attains its minimum at a vertex of the common polygon.
    poly=list(tri)
    for i in range(3):
        a,b,c=band[i],band[(i+1)%3],band[(i+2)%3]
        def side(p):
            return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
        poly=_clip_halfspace(poly,side,side(c)>=0,0)
        if not poly:
            return []
    x,y,h=plane
    return [z-x*u-y*v-h for u,v,z in poly]

def inspect(turn):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        parts=scene["parts"]
        faces=assemble_full.scene_faces(scene)
        occ=Occluders(faces)
        seam=parts["A-bodice-upper"].grid[12]
        bounds=[(tri,name,bbox(tri),depth_plane(tri)) for tri,_,name in faces]
        for side in ("far","near"):
            flap=parts["A-blouse-fall-"+side]
            # Each seam segment lies wholly within one support edge.
            def on(a,b,p):
                return abs(dist(a,p)+dist(p,b)-dist(a,b))<1e-9
            rail=flap.grid[0]
            for p,q in zip(rail,rail[1:]):
                assert any(on(a,b,p) and on(a,b,q) for a,b in zip(seam,seam[1:]))
            first=round(rail[0][0],4)
            gaps=[]
            for tri,_,_ in flap.faces():
                assert face_normal_z(*tri)>0
                box=bbox(tri)
                for other,name,rect,plane in bounds:
                    if name!=flap.name and plane and overlaps(box,rect):
                        if name=="A-waist-band":
                            gaps.extend(belt_gaps(tri,other,plane))
                        assert not intersect(tri,other,plane),(turn,side,name)
            assert gaps and min(gaps)>0
            hem=flap.grid[-1]
            runs=visible_runs_of_mark(hem,occ)
            print(turn,side,first,len(hem),runs,min(gaps),flush=True)
            assert runs
            band=parts["A-waist-band"]
            assert all(z>band.frame.depth_at_plane(f.Point(x,y)) for x,y,z in hem)

for turn in (31,26,36):
    inspect(turn)

# Straddle each half-column threshold and a change in knot count.
from math import asin, degrees
def corners(turn):
    with patch.dict(f.LAYOUT,turn=turn):
        parts=f.build()["parts"]
        return [parts["A-blouse-fall-"+s].grid[row][col]
                for s in ("near","far") for row in (0,-1) for col in (0,-1)]
for station in (7.5,7,6.5):
    angle=degrees(asin((.5-station/24)/(.29+.13*.875)))
    jump=max(map(dist,corners(angle-.001),corners(angle+.001)))
    print("corner motion",angle,jump)
    if "--continuous" in sys.argv:
        assert jump<.01
if "--continuous" in sys.argv:
    for station in (6,7,8):
        inspect(degrees(asin((.5-station/24)/(.29+.13*.875))))

# Column indices change when a knot enters at one end and leaves at the other.
# Recover the material fraction along the seam, then sample every row there.
def samples(turn):
    from bisect import bisect_right
    with patch.dict(f.LAYOUT,turn=turn):
        parts=f.build()["parts"]
        seam=parts["A-bodice-upper"].grid[12]
        for side in ("near","far"):
            grid=parts["A-blouse-fall-"+side].grid
            def position(p):
                for i,(a,b) in enumerate(zip(seam,seam[1:])):
                    if abs(dist(a,p)+dist(p,b)-dist(a,b))<1e-9:
                        return i+dist(a,p)/dist(a,b)
                raise AssertionError("point outside seam")
            knots=list(map(position,grid[0]))
            for k in range(81):
                u=knots[0]+(knots[-1]-knots[0])*k/80
                i=min(len(knots)-2,bisect_right(knots,u)-1)
                t=(u-knots[i])/(knots[i+1]-knots[i])
                for row in grid:
                    yield tuple(a+t*(b-a) for a,b in zip(row[i],row[i+1]))

if "--continuous" in sys.argv:
    for station in (6,7,8):
        angle=degrees(asin((.5-station/24)/(.29+.13*.875)))
        left,mid,right=[list(samples(angle+d)) for d in (-.001,0,.001)]
        motion=max(dist(p,q) for triple in zip(left,mid,right,strict=True)
                   for p in triple for q in triple)
        print("material motion",station,motion)
        assert motion<.01

# A turned outline does not tell us whether the chest projects toward us.
from math import atan2
for turn in (26,31,36):
    with patch.dict(f.LAYOUT,turn=turn):
        grid=f.build()["parts"]["A-bodice-upper"].grid
        for i in (0,8,12,16):
            a,b=grid[i][0],grid[i][-1]
            slope=degrees(atan2(a[1]-b[1],b[0]-a[0]))
            relief=grid[i][12][2]-(a[2]+b[2])/2
            print("section",turn,i,round(slope,2),round(relief,4))
