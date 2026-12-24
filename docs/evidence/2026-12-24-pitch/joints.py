"""Measure the nod independently of gaze and check the sliding cheek support."""
from unittest.mock import patch
from math import dist
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from source.lines import Occluders
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inside, inspect

def world(p):
    return {p.frame.support().local_to_world(v) for v in p.outline}

def inspect_pose(pitch):
    with patch.dict(f.LAYOUT,nod=pitch):
        scene=f.build()
        p=scene["parts"]
        assert not inspect(p)
        for k in ("left","right"):
            lock=p["A-hair-lock-"+k].grid[0]
            root=f.Point(*[sum(pair)/2 for pair in zip(*lock[:2])][:2])
            assert inside(p["A-hair-bangs"].outline,root)
        rear=p["A-hair-back"]
        assert all(face_normal_z(*tri)>0 for tri,_,_ in rear.faces())
        assert all(v in p["A-hat-brim-under"].grid[0] for v in rear.grid[0])
        assert len(world(p["A-face"])&world(p["A-neck"]))>=3
        eye=p["A-eye-right"].outline
        shape=[(q.u-eye[0].u,q.v-eye[0].v) for q in eye]
        _,nose,chin,*_=f.facial_axis()
        cheek=f.head_ring()[1::2]
        print(pitch,"nose/chin",nose,chin)
        return nose,chin,cheek,shape

base=inspect_pose(0)
for pitch in (4.5,9):
    nose,chin,cheek,shape=inspect_pose(pitch)
    assert nose[1]-base[0][1]>chin[1]-base[1][1]>0
    assert all(dist(a,b)<1e-9 for a,b in zip(cheek,base[2]))
    assert all(dist(a,b)<1e-9 for a,b in zip(shape,base[3],strict=True))

# Sample material behind the opening, without ink or translucent overlays.
mesh=Occluders(assemble_full.scene_faces(f.build()))
for y in (265,285,305):
    print("open to field",y,[x for x in range(550,611,5)
                              if not mesh.occluded(x,f.HEIGHT-y,-1.)])
