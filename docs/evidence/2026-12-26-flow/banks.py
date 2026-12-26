"""Check the fork, split and shoulder clearance in the actual assembled scene."""
from pathlib import Path
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from scripts.vector_visibility import depth_plane
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import intersect

for turn in range(26,37):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
    parts=scene['parts']
    body=parts['A-hair-fall-right'].grid
    rim=parts['A-hair-fall-right-rim'].grid
    assert all(body[i][0]==rim[i][1] for i in (*range(7),18))
    assert parts['A-hair-underlock'].grid[0]==parts['A-hair-fall-right-shade'].grid[6]
    faces=assemble_full.scene_faces(scene)
    xyz=np.array([t for t,_,_ in faces])
    lo,hi=xyz.min(axis=1),xyz.max(axis=1)
    hits=set()
    for name,obj in parts.items():
        if not name.startswith(('A-hair-fall-right','A-hair-brow-','A-hair-underlock')):
            continue
        mesh=obj.faces()
        sign=face_normal_z(*mesh[0][0])
        for j,(tri,_,_) in enumerate(mesh):
            assert face_normal_z(*tri)*sign>0,(name,j)
            for i in np.flatnonzero(((hi>=np.min(tri,axis=0))&(lo<=np.max(tri,axis=0))).all(axis=1)):
                other,_,owner=faces[i]
                if owner==name:
                    continue
                plane=depth_plane(other)
                if plane and intersect(tri,other,plane):
                    hits.add((name,owner))
    print(turn,hits,flush=True)
    assert not hits
