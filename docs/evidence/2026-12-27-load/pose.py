"""Use actual sleeve seats to verify the pelvic pivot and arm across loads."""
import math
import sys
from pathlib import Path
from unittest.mock import patch
from source.full import figure as f
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'2026-12-24-rib'))
from section import measure
sys.path.insert(0,str(root/'2026-12-27-corner'))
from probe import inspect

def metrics():
    parts=f.build()['parts']
    def seat(side):
        p=parts['A-'+side+'-sleeve'].frame.origin
        return p.u,f.HEIGHT-p.v
    a,b=seat('left'),seat('right')
    assert math.dist(a,f.shoulder_seat(-1))<1e-8 and math.dist(b,f.shoulder_seat(1))<1e-8
    mid=f.lerp2(a,b,.5)
    anchor=f.lerp2(f.pelvis_back(),f.LAYOUT['lap_supports'][1],.44)
    neck=f.lerp2(*(f.LAYOUT['collar_'+k][0] for k in ('left','right')),.5)
    chain=parts['A-arm'].grid
    assert parts['A-hand'].grid[0]==chain[-1]
    return (math.dist(a,b),math.dist(mid,anchor),math.dist(neck,f.LAYOUT['skull']),
            *chain[-1][2],*f.belt(.5,0))

for yaw in (26,31,36):
    with patch.dict(f.LAYOUT,f.loaded(0),turn=yaw):
        base=metrics()
    for balance in map(float,sys.argv[1:]):
        with patch.dict(f.LAYOUT,f.loaded(balance),turn=yaw):
            assert math.dist(base,metrics())<1e-7
            inspect()
            assert not measure(yaw)['hits']
            print(balance,yaw,'ok',flush=True)
