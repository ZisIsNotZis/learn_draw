"""Verify the shadow alone changes, with the globes in open light."""
from source.full import figure as f, assemble_full as a
from itertools import product
from unittest.mock import patch
from importlib.util import spec_from_file_location,module_from_spec
import sys
spec=spec_from_file_location("source.full.before_shadow",sys.argv[1])
before=module_from_spec(spec)
sys.modules[spec.name]=before
spec.loader.exec_module(before)
for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod),patch.dict(before.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        key,_,owners,(x,y),(u,v),stops=f.washes()[0]
        assert key=="brim" and before.washes()==f.washes()[1:]
        assert stops[1][0]==stops[2][0]==.5
        assert len(set(owners))==6
        for sign in (-1,1):
            cx,cy=f.orbit(sign)
            assert (cx-(x+u)/2)*(u-x)+(cy-(y+v)/2)*(v-y)>0
old,new=before.build(),f.build()
assert old.keys()==new.keys()
assert a.scene_faces(old)==a.scene_faces(new)
for key in ('pressure','lights','field','sheet_marks'):
    assert old[key]==new[key],key
assert a.mark_geometry(old)==a.mark_geometry(new)
print('27 shadow axes, identical nominal faces, ink, lights and field')
