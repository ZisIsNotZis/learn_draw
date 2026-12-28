"""Measure projected eye chords and disparity between pupil offsets."""
import math
from unittest.mock import patch
from itertools import product
from source.full import figure as f

def xy(p):
    return p.u,f.HEIGHT-p.v

for roll,nod in product((-2,1,4),(6,9,12)):
    ratios=[]
    for yaw in (29,32,35):
        with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
            eyes=f.eye_parts()
            lengths=[]
            centres=[]
            for side,sign in (('left',-1),('right',1)):
                lid=eyes['A-eye-'+side].outline
                a,b=map(xy,(lid[0],lid[36]))
                lengths.append(math.dist(a,b))
                pupil=eyes['A-pupil-'+side].outline
                centre=tuple(sum(row)/len(row) for row in zip(*map(xy,pupil)))
                centres.append(tuple(x-y for x,y in zip(centre,f.orbit(sign))))
            assert math.dist(*centres)<.1
            ratio=lengths[0]/lengths[1]
            ratios.append(ratio)
            print(roll,nod,yaw,*(round(n,3) for n in (*lengths,ratio,math.dist(*centres))))
    assert ratios[0]>ratios[1]>ratios[2]
