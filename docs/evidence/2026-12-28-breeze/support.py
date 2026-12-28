"""Cross eyes with expression and confirm collar attachment under load."""
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/('2026-12-'+d)) for d in ('16-gaze','26-facing')]
from containment import inside
from clearance import test
for w,turn in product((0,.5,1),(26,31,36)):
    with patch.dict(f.LAYOUT,dict(f.respond(w),turn=turn)):
        assert test(('A-collar-left','A-collar-right')),(w,turn)
        if turn!=31: continue
        for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
            with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
                eyes=f.eye_parts()
                face=f.build()['parts']['A-face'].outline
                for name,owner,_,pts,_ in eyes['_lash_marks']:
                    if not name.startswith(('A-waterlight-','A-lash-tuft-')): continue
                    support=face if name.startswith('A-lash-tuft-') else eyes[owner].outline
                    assert all(inside(support,f.Point(x,y)) for x,y,z in pts),(name,w,yaw,roll,nod)
        print(w,turn,'supported')
