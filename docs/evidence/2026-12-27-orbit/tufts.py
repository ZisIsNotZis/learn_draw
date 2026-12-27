"""Check the lash root, direction and cheek support as the head turns."""
from itertools import product
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inside

for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        parts=f.build()['parts']
        marks=f.eye_parts()['_lash_marks']
        count=0
        for key,owner,weight,line,ink in marks:
            if not key.startswith('A-cheek-lash-'): continue
            count+=1
            (x,y,_),(u,v,_)=line
            rim=parts[owner].outline[:37]
            assert any(abs((x-a.u)*(b.v-a.v)-(y-a.v)*(b.u-a.u))<1e-7 and
                       (x-a.u)*(x-b.u)+(y-a.v)*(y-b.v)<=0
                       for a,b in zip(rim,rim[1:])),key
            tip=f.Point(u,v)
            assert inside(parts['A-face'].outline,tip),(key,yaw,roll,nod)
            assert not inside(parts[owner.replace('lower-lid','eye')].outline,tip)
        assert count==6
        print(yaw,roll,nod,count)
