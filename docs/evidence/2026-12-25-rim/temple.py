"""Test far-temple depth against all layers of the exposed eye around the canthus."""
from source.full import figure as f,assemble_full as a
from source.lines import Occluders,densify
from unittest.mock import patch
from itertools import product
from collections import Counter
import sys
def measure():
    scene=f.build()
    faces=a.scene_faces(scene)
    keys=('eye','iris','iris-deep','pupil','glint','lash','upper-lid','socket','lower-lid','brow')
    face={k:Occluders([t for t in faces if t[2]=='A-'+k+'-left']) for k in keys}
    strand='A-hair-fall-left'
    fan=scene['parts'][strand]
    rail=next(pts for n,_,_,_,pts in a.mark_geometry(scene) if n==strand+'-outer')
    assert tuple(row[0] for row in fan.grid)==tuple(rail)
    counts=Counter()
    for p in densify(rail):
        for k,occ in face.items():
            if occ.occluded(*p):
                counts[k]+=1
    print(yaw,roll,rail[0][2],dict(counts))
    if '--front' in sys.argv:
        assert not counts
        assert min(p[2] for p in rail)>f.LASH_Z+.004
for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        measure()
