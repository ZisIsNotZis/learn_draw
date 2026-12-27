"""Audit both directions of shoulder roll about the pelvis under chest turn."""
import math
import sys
from pathlib import Path
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test

def pose(balance,turn):
    layout=f.loaded(balance)
    with patch.dict(f.LAYOUT,layout,turn=turn):
        a,b=f.shoulder_seat(-1),f.shoulder_seat(1)
        s,e,w=f.arm_chain()
        assert s==b
        r=f.chest()[1]
        for p,q,k in ((s,e,2.17),(e,w,1.63)):
            assert abs(math.dist(p,q)-k*r)<1e-8
        mid=f.lerp2(a,b,.5)
        x,y=f.belt(.5,0)
        neck=f.lerp2(*(layout['collar_'+side][0] for side in ('left','right')),.5)
        print(balance,turn,*[round(t,2) for t in (
            math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),
            math.degrees(math.atan2(mid[0]-x,y-mid[1])),
            math.dist(neck,layout['skull']), math.dist(a,b), *e,*w)],flush=True)
        return test(('A-left-cuff','A-right-cuff','A-left-sleeve','A-right-sleeve',
                     'A-far-arm','A-arm','A-bodice-upper','A-bow-ribbon',
                     'A-hair-underlock','A-hair-fall-right','A-hair-fall-right-shade',
                     'A-hair-fall-right-rim','A-hair-back','A-hair-temple','A-hair-bangs'))

if __name__=='__main__':
    failures=[(float(b),turn) for b in sys.argv[1:] for turn in (31,26,36)
              if not pose(float(b),turn)]
    assert not failures,failures
