"""Measure what was held fixed between the Return and Carpus constructions."""
from source.full import figure as f
from itertools import product
from unittest.mock import patch
from hashlib import sha256

for w,dx,dy in product((0,.5,1),(-8,0,8),(-8,0,8)):
    pose=f.respond(w)
    far,knee,(x,y)=pose['lap_supports']
    pose.update(lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=pose['seat_depth']-dx)
    with patch.dict(f.LAYOUT,pose):
        parts=f.build()['parts']
        arm=parts['A-arm'].grid
        hand=parts['A-hand'].grid
        grip=parts['A-finger-1'].grid
        train=parts['A-skirt-teal'].grid
        assert arm[-1]==hand[0]
        assert grip[1][0]==train[f.TRAIN_BEND+5][-1]
        assert hand[-1][0]==grip[0][0]
        fixed=(f.arm_chain(),arm[:14],arm[-1],hand[-1][0],train)
        print(w,dx,dy,sha256(repr(fixed).encode()).hexdigest())
