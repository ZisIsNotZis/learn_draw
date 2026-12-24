"""Apply existing attachment checks at the actual yaw, roll and pitch."""
from pathlib import Path
import sys
from source.full import figure as f
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'2026-12-16-gaze'))
from containment import inspect
layout=f.LAYOUT
pose=tuple(layout[k] for k in ('head_turn','eye_roll','nod'))
print(pose)
print('tip',f.skull_point(0,.39,1.),'chin',f.facial_axis()[2])
from source.full import assemble_full
from source.lines import Occluders
from containment import inside,edges,crosses
from math import dist
scene=f.build()
parts=scene['parts']
errors=inspect(parts)
print(errors)
assert all(k.startswith("A-iris-") for k in errors)
face=parts['A-face'].outline
for name,part in parts.items():
    if name.startswith(('A-eye-','A-upper-lid-','A-lash-','A-brow-')):
        assert all(inside(face,p) for p in part.outline),name
        assert not any(crosses(a,b) for a in edges(part.outline) for b in edges(face)),name
for side in ('left','right'):
    def ring(k):
        return parts['A-'+k+'-'+side].outline
    eye=ring('eye')
    assert ring('lower-lid')[:37]==eye[:37]
    assert ring('socket')[:37]==eye[36:]+eye[:1]
    nasal,outer=(0,36) if side=='left' else (36,0)
    for i,j in ((nasal,0),(outer,24)):
        a,b=eye[i],ring('lash')[j]
        assert dist((a.u,a.v),(b.u,b.v))<1e-7
faces=assemble_full.scene_faces(scene)
rail=next(pts for n,_,_,_,pts in assemble_full.mark_geometry(scene) if n=='A-hair-fall-left-outer')
assert min(p[2] for p in rail)>f.LASH_Z+.004
mouth=parts['A-mouth']
occ=Occluders([t for t in faces if t[2]!=mouth.name])
assert all(inside(face,p) for p in mouth.outline)
lip=[mouth.frame.support().local_to_world(p) for p in mouth.outline]
tip=f.nose_mark()[3]
assert not any(occ.occluded(*p) for p in [*lip,*tip])
assert min(p[1] for p in tip)>max(p[1] for p in lip)
