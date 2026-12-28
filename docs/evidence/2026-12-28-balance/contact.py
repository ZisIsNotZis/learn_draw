"""Check actual support and joint continuity across the pose grid."""
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from math import dist
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
import clearance

def test(case):
    welcome,dx,dy = case
    pose = f.respond(welcome)
    far,knee,(x,y) = pose['lap_supports']
    pose.update(reaching=True,lap_supports=(far,knee,(x+dx,y+dy)),
                seat_depth=pose['seat_depth']-dx)
    with patch.dict(f.LAYOUT,pose):
        keys = ('A-hand','A-thumb',*(f'A-finger-{i}' for i in range(1,5)))
        assert clearance.test((*keys,'A-arm','A-right-sleeve','A-right-cuff','A-far-arm'))
        parts = f.build()['parts']
        hand = {k:parts[k] for k in keys}
        cloth = [parts[k] for k in ('A-skirt-front','A-skirt-teal',*(t[0] for t in f.TUCKS))]
        gap,key,owner,u,v = f.first_touch(hand,cloth)
        assert abs(gap)<1e-10 and owner=='A-skirt-front', (case,gap,key,owner)
        assert parts['A-arm'].grid[-1]==hand['A-hand'].grid[0]
        s,e,w = f.arm_chain()
        r = f.chest()[1]
        assert abs(dist(s,e)/r-2.17)<1e-8 and abs(dist(e,w)/r-1.63)<1e-8
        with patch.dict(f.LAYOUT,reaching=False):
            travel = dist(w,f.arm_chain()[2])
        return case,key,round(u,2),round(f.HEIGHT-v,2),round(travel,2)

if __name__=='__main__':
    with ProcessPoolExecutor(6) as pool:
        for record in pool.map(test,product((0,.5,1),(-8,0,8),(-8,0,8))):
            print(record)
