"""Check the displaced shoulder through its turn, including surfaces under the bow."""
from pathlib import Path
from unittest.mock import patch
import sys
import numpy as np
from source.full import figure as f, assemble_full, ribbon
from source.parts.frames import face_normal_z
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import intersect, depth_plane


def check(turn):
    with patch.dict(f.LAYOUT, turn=turn):
        scene = f.build()
    parts = scene['parts']
    sleeve, cuff, arm = [parts['A-'+k] for k in ('left-sleeve','left-cuff','far-arm')]
    for a,b in [('terminal_left','contact_left'),('terminal_right','contact_right')]:
        p,q = [part.frame.support().local_to_world(part.anchors[key].point)
               for part,key in ((sleeve,a),(cuff,b))]
        assert np.allclose(p,q)
    # Sleeve shadow belongs on upper arms only, never on palm or digits.
    for k in ("A-hand","A-thumb",*(f"A-finger-{i}" for i in range(1,5))):
        assert {dye for _,dye,_ in parts[k].faces()} == {parts[k].front_fill}
    for k in ("A-arm","A-far-arm"):
        assert len({dye for _,dye,_ in parts[k].faces()}) == 2
    faces=assemble_full.scene_faces(scene)
    tri=np.array([t for t,_,_ in faces])
    lo,hi=tri.min(axis=1),tri.max(axis=1)
    hits=set()
    for t,_,owner in arm.faces():
        assert face_normal_z(*t)>0
        indices=np.flatnonzero(((lo<=np.max(t,axis=0))&(hi>=np.min(t,axis=0))).all(axis=1))
        for i in indices:
            other,_,name=faces[i]
            plane=depth_plane(other)
            if name!=owner and plane and intersect(t,other,plane):
                hits.add(name)
    print(turn,'collisions',hits,flush=True)
    assert not hits


for turn in range(26,37):
    check(turn)
for scale in (.85,1.,1.15):
    with patch.object(f,'TORSO_SCALE',scale):
        silk=f.build()['parts'][ribbon.OWNER]
    count=ribbon.STEPS//3*2*(len(silk.grid[0])-1)
    faces=silk.faces()
    assert all(face_normal_z(*t)<0 for t,_,_ in faces[:count]+faces[-count:])
    print('cut ends remain reversed',scale)
