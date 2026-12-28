"""Projected directions and cross-section width at the loaded wrist."""
from math import hypot,atan2,degrees
from itertools import product
from unittest.mock import patch
from source.full import figure as f

def axis(row):
    return tuple((a+b)/2 for a,b in zip(row[0][:2],row[-1][:2]))

def vector(a,b):
    return b[0]-a[0],a[1]-b[1]

def width(row,v):
    x,y=vector(row[0],row[-1])
    return abs(x*v[1]-y*v[0])/hypot(*v)

def inspect():
    scene=f.build()
    parts=scene['parts']
    arm=parts['A-arm'].grid
    hand=parts['A-hand'].grid
    assert arm[-1]==hand[0]
    # Compare travel on either side over about one wrist span.
    a=vector(axis(arm[-4]),axis(arm[-1]))
    b=vector(axis(hand[0]),axis(hand[1]))
    angle=degrees(atan2(a[0]*b[1]-a[1]*b[0],sum(x*y for x,y in zip(a,b))))
    return [round(x,2) for x in (angle,width(arm[-1],a),width(hand[0],b),width(hand[-1],b))]

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        print(dx,dy,*inspect())
