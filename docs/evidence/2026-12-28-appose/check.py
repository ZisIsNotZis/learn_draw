"""Measure the shared edges, actual pen clearance and cloth contact through release."""
from pathlib import Path
from unittest.mock import patch
import sys,math,runpy
from source.full import figure as f
base=Path(__file__).resolve().parents[1]
def inspect(t):
    scene=f.build()
    fingers=[scene['parts'][f'A-finger-{i}'].grid for i in range(1,5)]
    widths=scene['pressure']
    distances=[]
    for i,(a,b) in enumerate(zip(fingers,fingers[1:]),1):
        for j,(left,right) in enumerate(zip(a,b,strict=True)):
            p,q=left[-1],right[0]
            space=math.dist(p[:2],q[:2])
            ink=sum(math.hypot(*widths[k][j]) for k in
                    (f'A-finger-{i}-side-1',f'A-finger-{i+1}-side0'))
            assert ink<=space*.46+1e-8
            if j and j<=7:
                distances.append(space)
                if t==0:
                    assert math.dist(p,q)<1e-8 and ink<1e-8
                else:
                    assert space>0
    print('release',t,'bank range',min(distances),max(distances),flush=True)
if __name__=='__main__':
    for step in range(9):
        t=step/8
        with patch.dict(f.LAYOUT,f.respond(t)):
            inspect(t)
            for test in ('16-hand/proof','16-hand/visibility'):
                runpy.run_path(str(base/('2026-12-'+test+'.py')))
            if step==8:
                runpy.run_path(str(base/'2026-12-27-fan/gaps.py'))
