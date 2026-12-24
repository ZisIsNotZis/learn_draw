"""Check curl orientation, boundary simplicity and depth against the moving portrait."""
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.parts.frames import face_normal_z
from scripts.articulated_construction import triangulate_polygon,Point
from scripts.vector_visibility import bbox,overlaps,depth_plane,_positive_area_overlap
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import intersect
key="A-hair-lock-right"
for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        lock=scene['parts'][key]
        tris=lock.faces()
        sign=face_normal_z(*tris[0][0])
        flips=sorted(set(i//2 for i,(t,_,_) in enumerate(tris) if face_normal_z(*t)*sign<=0))
        if '--negative' in sys.argv:
            print(yaw,roll,flips)
            assert flips == ([42] if roll != 4 else []), (yaw,roll,flips)
            continue
        assert not flips,(yaw,roll,flips)
        grid=lock.grid
        rim=[Point(x,y) for x,y,z in [r[0] for r in grid]+[r[1] for r in grid[::-1]]]
        triangulate_polygon(rim)
        z=grid[0][0][2]
        local=[(t,k) for t,_,k in assemble_full.scene_faces(scene) if k!=key and
               min(p[2] for p in t)<=z<=max(p[2] for p in t)]
        for tri,_,_ in tris:
            for other,name in local:
                if overlaps(bbox(tri),bbox(other)):
                    assert not (all(p[2]==z for p in other) and _positive_area_overlap(tri,other)),name
                    assert depth_plane(other) and not intersect(tri,other,depth_plane(other)),name
        print(yaw,roll,'clear',flush=True)
