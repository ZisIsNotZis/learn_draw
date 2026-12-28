"""Measure the shared seam, turned depth and free lip under hip and knee motion."""
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import math
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
import clearance

def test(case):
    welcome,dx,dy=case
    pose=f.respond(welcome)
    far,knee,(x,y)=pose['lap_supports']
    pose.update(lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=pose['seat_depth']-dx)
    with patch.dict(f.LAYOUT,pose):
        assert clearance.test(),case
        parts=f.build()['parts']
        band=parts['A-underskirt'].grid
        assert parts['A-skirt-front'].grid[-1]==band[0]
        mid=(len(band)+1)//2
        for j in range(f.TUCKS[-1][2],len(band[0])):
            for i in range(2,mid):
                a,b=band[i][j],band[2*mid-i][j]
                assert math.dist(a[:2],b[:2])<1e-8 and a[2]<b[2]
        crown=max(band[0][f.TUCKS[-1][2]:],key=lambda p:p[1])
        return case,round(crown[0],2),round(f.HEIGHT-crown[1],2),round(band[0][-1][1]-band[mid][-1][1],2)

if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:
        for record in pool.map(test,product((0,.5,1),(-8,0,8),(-8,0,8))):
            print(record)
