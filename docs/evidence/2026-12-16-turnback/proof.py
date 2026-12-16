"""Keep all contact checks and require the free half alone to face away."""
from pathlib import Path
from unittest.mock import patch
from itertools import combinations
import sys
from source.full import figure as f
from source.parts.frames import face_normal_z
here=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(here/"2026-12-16-hat"))
sys.path.insert(0,str(here/"2026-12-16-gaze"))
from crossings import bbox,overlaps,intersect,depth_plane
from containment import crosses,edges

def verify(parts):
    band=parts["A-underskirt"]
    assert band.grid[0]==parts["A-skirt-front"].grid[-1]
    assert f.lap_marks(parts)[0][3]==band.grid[-1]
    for part in parts.values():
        if part is not band:
            assert all(face_normal_z(*tri)>0 for tri,_,_ in part.faces()),part.name
    n=8  # both cuts have eight intervals before the crease
    for rows in (band.grid[:n+1],band.grid[n:]):
        rim=list(rows[0])+[r[-1] for r in rows[1:]]+list(rows[-1][-2::-1])+[r[0] for r in rows[-2:0:-1]]
        ring=[f.Point(x,y) for x,y,z in rim]
        assert len(set(ring))==len(ring)
        assert not any(crosses(a,b) for a,b in combinations(edges(ring),2))
    first,last=[],[]
    for i,(tri,color,_) in enumerate(band.faces()):
        front=i<2*n*(len(band.grid[0])-1)
        assert (1 if front else -1)*face_normal_z(*tri)>0
        assert color==(f.MINT if front else f.PALE_BLUE)
        (first if front else last).append((tri,bbox(tri),depth_plane(tri)))
    assert not any(intersect(t,u,p) for t,b,_ in first for u,r,p in last if overlaps(b,r))

base=f.LAYOUT["lap_supports"]
for i in range(3):
    for delta in (-8,0,8):
        supports=list(base)
        x,y=supports[i]
        supports[i]=(x,y+delta)
        with patch.dict(f.LAYOUT,lap_supports=supports):
            verify(f.lower_parts())
            far,near,hip=supports
            for x,y in supports:
                v=(x-far[0])/(hip[0]-far[0])
                px,py,_=f.lap_point(1,v)
                assert abs(px-x)<1e-7 and abs(py-(f.HEIGHT-y))<1e-7
print("nine joint and orientation checks passed")
