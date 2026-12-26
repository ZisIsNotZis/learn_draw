"""Compare swept apron triangles with all nearby surfaces, both windings."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
import numpy as np
from source.full import figure as f,assemble_full
from source.parts.frames import face_normal_z
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import depth_plane,intersect

def check():
    scene=f.build()
    parts=scene['parts']
    with patch.object(f,'SLING',0.):
        base=f.lower_parts()
    assert parts['A-skirt-front'].grid[-1]==parts['A-underskirt'].grid[0]
    faces=assemble_full.scene_faces(scene)
    tris=np.array([t for t,_,_ in faces])
    lo,hi=tris.min(axis=1),tris.max(axis=1)
    hits=Counter()
    flipped=Counter()
    for key in ('A-skirt-front','A-underskirt',*(t[0] for t in f.TUCKS)):
        for (p,_,_),(q,_,_) in zip(parts[key].faces(),base[key].faces(),strict=True):
            if p==q:
                continue
            if face_normal_z(*p)*face_normal_z(*q)<=0:
                flipped[key]+=1
            a,b=np.min(p,axis=0),np.max(p,axis=0)
            for j in np.flatnonzero(((hi>=a)&(lo<=b)).all(axis=1)):
                t,_,owner=faces[j]
                if t==p: continue
                if face_normal_z(*t)<0: t=t[::-1]
                plane=depth_plane(t)
                if plane and intersect(p,t,plane): hits[key,owner]+=1
    print(f.SLING,flipped,hits,flush=True)
    return not hits and not flipped

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        print(dx,dy,flush=True)
        assert check()
