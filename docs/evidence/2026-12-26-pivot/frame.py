"""Check skull, jaw, neck and load-bearing supports against the source pose."""
from importlib.util import spec_from_file_location, module_from_spec
from itertools import combinations, product
from math import dist
from pathlib import Path
from unittest.mock import patch
import sys
from source.full import figure as f
from scripts.articulated_construction import triangulate_polygon
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges, crosses

spec=spec_from_file_location('source.full.reference_pose',sys.argv[1])
base=module_from_spec(spec)
sys.modules[spec.name]=base
spec.loader.exec_module(base)

def points(p):
    return [p.frame.support().local_to_world(q) for q in p.outline]

for weight in (-1.,0.,1.):
    with patch.dict(base.LAYOUT,base.poise(weight)),patch.dict(f.LAYOUT,f.poise(weight)):
        ctrl=base.build()['parts']
        trial=f.build()['parts']
        for key in ('A-arm','A-hand','A-skirt-front','A-bodice-upper','A-far-arm'):
            assert ctrl[key].grid==trial[key].grid
        def radius(layout):
            pivot=f.lerp2(layout['collar_left'][0],layout['collar_right'][0],.5)
            return dist(pivot,layout['skull'])
        assert abs(radius(f.LAYOUT)-radius(f.poise(0)))<1e-8
        print(weight,radius(f.LAYOUT),f.head_ring()[0])

for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        p=f.build()['parts']
        neck=p['A-neck']
        assert len(set(points(neck)) & set(points(p['A-face'])))>=3
        assert not any(crosses(a,b) for a,b in combinations(edges(neck.outline),2))
        assert len(triangulate_polygon(neck.outline))==len(neck.outline)-2
        assert all(v in p['A-hat-brim-under'].grid[0] for v in p['A-hair-back'].grid[0])
