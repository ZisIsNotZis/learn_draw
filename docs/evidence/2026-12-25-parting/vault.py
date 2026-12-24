"""Where does a parted lock run off the forehead and expose the hair behind?"""
from itertools import product
from unittest.mock import patch
from source.full import figure as f

def spans(ring,row):
    y=f.HEIGHT-row
    xs=sorted(a.u+(b.u-a.u)*(y-a.v)/(b.v-a.v)
              for a,b in zip(ring,ring[1:]+ring[:1])
              if min(a.v,b.v)<=y<max(a.v,b.v))
    return [(round(a,1),round(b,1)) for a,b in zip(xs[::2],xs[1::2],strict=True)]

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts=f.build()["parts"]
        face=parts["A-face"].outline
        hair=parts["A-hair-bangs"].outline
        for y in (175,185,195,205):
            print(yaw,roll,y,spans(face,y),spans(hair,y))
