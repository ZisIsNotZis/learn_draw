"""Audit intentional overlaps at the fringe without removing the pupil or highlight."""
from itertools import combinations,product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from scripts.vector_visibility import visible_fragments, bbox, overlaps, depth_plane
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/d) for d in ('2026-12-16-gaze','2026-12-16-hat')]
from containment import inside,crosses,edges
from crossings import intersect

def area(r):
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(r,r[1:]+r[:1])))/2

def check():
    scene=f.build()
    parts=scene['parts']
    locks={k for k in parts if k.startswith('A-hair-brow-')}
    faces=assemble_full.scene_faces(scene)
    for name in sorted(locks):
        grid=parts[name].grid
        assert all(inside(parts['A-hair-bangs'].outline,f.Point(x,y)) for x,y,z in grid[0]),name
        ring=[f.Point(x,y) for x,y,z in [r[0] for r in grid]+[r[1] for r in reversed(grid)]]
        assert not any(crosses(a,b) for a,b in combinations(edges(ring),2))
        for (a,b),(c,d) in zip(grid,grid[1:]):
            assert min(face_normal_z(*t) for t in ((a,b,c),(c,b,d),(a,b,d),(a,d,c)))>0
        z=grid[0][0][2]
        local=[(t,owner,depth_plane(t)) for t,_,owner in faces
               if owner!=name and min(v[2] for v in t)<=z<=max(v[2] for v in t)]
        for tri,_,owner in faces:
            if owner!=name:
                continue
            for t,key,plane in local:
                if plane and overlaps(bbox(tri),bbox(t)):
                    assert not intersect(tri,t,plane),(name,key)
    for part in ('pupil','glint','lash','iris'):
        name='A-'+part+'-right'
        own=[t for t,_,k in faces if k==name]
        rect=bbox([p for t in own for p in t])
        z=own[0][0][2]
        local=[t for t in faces if overlaps(rect,bbox(t[0])) and max(p[2] for p in t[0])>=z-1e-6]
        def shown(drop):
            return sum(area(r) for r,_,k in visible_fragments([t for t in local if t[2] not in drop]) if k==name)
        actual=shown(set())
        if part in ('pupil','glint'):
            assert abs(sum(map(area,own))-actual)<1e-5,(name,actual)
        else:
            print(yaw,roll,name,round(actual,2),round(shown(locks)-actual,2))

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        check()
