"""Check the free end of the shoulder curl for foldover and surface crossings."""
from itertools import product, combinations
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.parts.frames import face_normal_z
from scripts.vector_visibility import bbox,overlaps,depth_plane
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import intersect
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import crosses, edges

key = 'A-hair-shoulder-loop'
def check():
    scene = f.build()
    grid = scene['parts'][key].grid
    contour = [f.Point(x,y) for x,y,z in ([r[0] for r in grid]+[r[1] for r in reversed(grid)])]
    assert not any(crosses(a,b) for a,b in combinations(edges(contour),2))
    for (a,b),(c,d) in zip(grid,grid[1:]):
        assert min(face_normal_z(*t) for t in ((a,b,c),(c,b,d),(a,b,d),(a,d,c)))>0
    bounds = bbox([p for row in grid for p in row])
    faces = assemble_full.scene_faces(scene)
    local = [(t,n,bbox(t),depth_plane(t)) for t,_,n in faces
             if n!=key and overlaps(bounds,bbox(t)) and max(v[2] for v in t)>=.388]
    for t,_,n in faces:
        if n!=key:
            continue
        box = bbox(t)
        for other,name,rect,plane in local:
            if plane and overlaps(box,rect):
                assert not intersect(t,other,plane),(name,t)
    print(roll,turn,len(local))

for roll,turn in product((1,-2,4),(31,*range(26,31),*range(32,37))):
    with patch.dict(f.LAYOUT,eye_roll=roll,turn=turn):
        check()
