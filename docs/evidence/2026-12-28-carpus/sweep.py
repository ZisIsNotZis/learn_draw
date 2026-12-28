"""Check both triangle diagonals and the complete moving contact assembly."""
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from unittest.mock import patch
from pathlib import Path
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
import clearance

def verify(case):
    w,dx,dy=case
    pose=f.respond(w)
    far,knee,(x,y)=pose['lap_supports']
    pose.update(lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=pose['seat_depth']-dx)
    with patch.dict(f.LAYOUT,pose):
        parts=f.build()['parts']
        keys=['A-arm','A-hand','A-thumb',*(f'A-finger-{i}' for i in range(1,5))]
        for key in keys:
            g=parts[key].grid
            for i,(u,v) in enumerate(zip(g,g[1:])):
                for a,b,c,d in zip(u,u[1:],v,v[1:]):
                    for p,q,r in ((a,b,c),(c,b,d),(a,b,d),(a,d,c)):
                        if (q[0]-p[0])*(r[1]-p[1]) >= (q[1]-p[1])*(r[0]-p[0]):
                            return case,key,i
        assert parts['A-finger-1'].grid[1][0]==parts['A-skirt-teal'].grid[f.TRAIN_BEND+5][-1]
        if not clearance.test(keys): return case,'crossing'

if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:
        failures=list(filter(None,pool.map(verify,product((0,.5,1),(-8,0,8),(-8,0,8)))))
        print('failures',failures)
        assert not failures
