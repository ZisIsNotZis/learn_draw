"""Compare identical arc-length spans around the seam, regardless of sampling."""
from itertools import product
from math import atan2,degrees,dist
from unittest.mock import patch
from source.full import figure as f

def along(points,length):
    for a,b in zip(points,points[1:]):
        step=abs(a-b)
        if length<=step:
            return a+(b-a)*length/step
        length-=step
    raise ValueError("short side")

def angle(a,b):
    v=b/a
    return abs(degrees(atan2(v.imag,v.real)))

def centre(row):
    return sum(complex(p[0],-p[1]) for p in (row[0],row[-1]))/2

def sample():
    s=f.build()['parts']
    arm,palm,thumb,digit=[s['A-'+k].grid for k in ('arm','hand','thumb','finger-4')]
    assert arm[-1]==palm[0] and thumb[0]==(palm[0][0],palm[1][0])
    assert digit[0]==palm[-1][-2:]
    wrist=centre(arm[-1])
    span=dist(arm[-1][0][:2],arm[-1][-1][:2])
    fore=[centre(row) for row in arm[::-1]]
    hand=[centre(row) for row in palm]
    def turn(t):
        return angle(wrist-along(fore,span*t),along(hand,span*t)-wrist)
    def peak(path):
        return max(angle(b-a,c-b) for a,b,c in zip(path,path[1:],path[2:]))
    def edge(grid,i):
        return [complex(row[i][0],-row[i][1]) for row in grid]
    outer=edge(arm[-7:],-1)+edge(palm[1:],-1)
    inner=edge(arm[-7:],0)+edge(thumb[1:],0)
    centreline=fore[6:0:-1]+hand
    pinky=angle(outer[-1]-outer[-2],edge(digit,-1)[1]-outer[-1])
    return [turn(.5),turn(1),peak(centreline),peak(outer),peak(inner),pinky]

if __name__=='__main__':
    print("response dx dy half full axis outer inner pinky")
    for w,dx,dy in product((0,.5,1),(-8,0,8),(-8,0,8)):
        pose=f.respond(w)
        far,knee,(x,y)=pose['lap_supports']
        pose.update(lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=pose['seat_depth']-dx)
        with patch.dict(f.LAYOUT,pose):
            print(w,dx,dy,*(round(v,2) for v in sample()))
