"""Both triangles must retain the orientation of the root through every turn."""
from itertools import product, combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import crosses, edges
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z

for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT, head_turn=yaw,eye_roll=roll,nod=nod):
        parts=f.build()['parts']
        for key in ('curl-left','lock-left','lock-right'):
            grid=parts['A-hair-'+key].grid
            rim=[f.Point(a[0],a[1]) for a,b in grid]+[f.Point(b[0],b[1]) for a,b in reversed(grid)]
            assert not any(crosses(a,b) for a,b in combinations(edges(rim),2)),(yaw,roll,nod,key)
            normals=[face_normal_z(*tri) for (a,b),(c,d) in zip(grid,grid[1:])
                     for tri in ((a,c,d),(a,d,b),(a,c,b),(b,c,d))]
            assert min(normals)*max(normals)>0,(yaw,roll,nod,key,[i for i,n in enumerate(normals) if n*normals[0]<=0])
        print(yaw,roll,nod,'consistent')
