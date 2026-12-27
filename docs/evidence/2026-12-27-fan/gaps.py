"""At native resolution does air remain between adjacent free fingers after ink?"""
from itertools import product
from unittest.mock import patch
from source.full import figure as f
import math

def gap(a,b):
    # Horizontal cut between the two facing banks. Include joins as
    # stations, avoiding sampling at a row selected from a render.
    def bank(col):
        points=[row[col] for row in (a if col else b)[1:]]
        assert all(q[1]<p[1] for p,q in zip(points,points[1:]))
        return points
    left,right=bank(-1),bank(0)
    def line(points,y):
        for a,b in zip(points,points[1:]):
            if a[1]>=y>=b[1]:
                slope=(b[0]-a[0])/(b[1]-a[1])
                return a[0]+(y-a[1])*slope,math.hypot(1,slope)
    ys=[q[1] for q in left+right if max(left[-1][1],right[-1][1])<=q[1]<=min(left[0][1],right[0][1])]
    margins=[]
    for y in ys:
        a,u=line(left,y)
        b,v=line(right,y)
        margins.append(b-a-(u+v)*f.LINE_POLICY["contact"][1]/2)
    assert min(margins)>0, margins
    return min(margins),max(margins)

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        parts=f.build()['parts']
        digits=[parts['A-finger-'+str(i)].grid for i in range(2,5)]
        print(dx,dy,[tuple(round(v,2) for v in gap(a,b)) for a,b in zip(digits,digits[1:])])
