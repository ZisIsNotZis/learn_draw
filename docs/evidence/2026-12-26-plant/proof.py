"""Compare both reaches at the same supports without teacher or raster input."""
from pathlib import Path
import sys
import numpy as np
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import intersect, depth_plane

def inspect(plant):
    with patch.object(f,'PLANT',plant):
        scene=f.build()
    parts=scene['parts']
    assert set(parts)==f.declared_parts()
    faces=assemble_full.scene_faces(scene)
    tri=np.array([t for t,_,_ in faces])
    lo,hi=tri.min(axis=1),tri.max(axis=1)
    issues=set()
    for key,part in parts.items():
        if not key.startswith('A-far-') or key=='A-far-reverse':
            continue
        for t,_,owner in part.faces():
            if face_normal_z(*t)<=0:
                issues.add((key,'winding'))
            for i in np.flatnonzero(((lo<=np.max(t,axis=0))&(hi>=np.min(t,axis=0))).all(axis=1)):
                other,_,name=faces[i]
                plane=depth_plane(other)
                if name!=owner and plane and intersect(t,other,plane):
                    issues.add((key,name))
    palm=parts['A-far-palm'].grid
    assert palm[0]==parts['A-far-arm'].grid[-1]
    for k in range(4):
        assert parts['A-far-digit-'+str(k)].grid[0]==palm[-1][k:k+2]
    seat=parts['A-underskirt'].grid[f.PAD_ROW][f.PAD_COL]
    assert parts["A-far-thumb"].grid[0]==(palm[2][-1],palm[1][-1])
    assert (palm[0][-1]==seat)==plant
    assert not issues,issues
    print(plant,issues,seat,palm[0][-1],flush=True)
    return parts,issues

from itertools import product
far,knee,(x,y)=f.LAYOUT['lap_supports']
for turn,dx,dy in product((26,31,36),(-8,0,8),(-8,0,8)):
    print(turn,dx,dy,flush=True)
    with patch.dict(f.LAYOUT,turn=turn,lap_supports=(far,knee,(x+dx,y+dy)),
                    seat_depth=f.LAYOUT['seat_depth']-dx):
        free,_=inspect(False)
        load,_=inspect(True)
        for key in f.lower_parts():
            for (p,_,_),(q,_,_) in zip(free[key].faces(),load[key].faces(),strict=True):
                assert face_normal_z(*p)*face_normal_z(*q)>0,key
        for pose in (free,load):
            assert pose['A-skirt-front'].grid[-1]==pose['A-underskirt'].grid[0]
        a,b=[pose['A-underskirt'].grid[f.PAD_ROW][f.PAD_COL] for pose in (free,load)]
        assert a[1]>b[1] and a[0]==b[0] and a[2]==b[2]
