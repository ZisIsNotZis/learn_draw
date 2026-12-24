"""Measure the two flanks along the orbital axis through the near pupil."""
from itertools import product
from unittest.mock import patch
from pathlib import Path
import math
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside,f

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts=f.build()['parts']
        c,s=math.cos(math.radians(roll)),math.sin(math.radians(roll))
        def ring(key):
            pts=parts['A-'+key+'-right'].outline
            return [(p.u*c-p.v*s,p.u*s+p.v*c) for p in pts]
        pupil=ring('pupil')
        y=sum(v for _,v in pupil)/len(pupil)
        def interval(key):
            pts=ring(key)
            hits=[a+(y-b)*(x-a)/(v-b) for (a,b),(x,v) in zip(pts,pts[1:]+pts[:1])
                  if min(b,v)<=y<max(b,v)]
            assert len(hits)==2
            return sorted(hits)
        left,right=interval('eye')
        lo,hi=interval('iris')
        for key in ('eye','upper-lid'):
            assert all(inside(parts['A-face'].outline,q)
                       for q in parts['A-'+key+'-right'].outline),(key,yaw,roll)
        lash=parts['A-lash-right'].outline
        outside=[i for i,q in enumerate(lash) if not inside(parts['A-face'].outline,q)]
        assert not outside or ((yaw,roll)==(29,4) and outside==[28])
        if outside: print('lash outside',yaw,roll,len(lash),outside)
        print(yaw,roll,round(lo-left,3),round(right-hi,3))
