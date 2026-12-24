"""Check the common jaw, ear and neck chains in world space."""
from itertools import product
from unittest.mock import patch
from source.full import figure as f
from scripts.articulated_construction import Point,triangulate_polygon

for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        parts=f.build()['parts']
        def boundary(name):
            part=parts['A-'+name]
            world=part.frame.support().local_to_world
            pts=[tuple(round(v,7) for v in world(t)[:2]) for t in part.outline]
            triangulate_polygon([Point(*p) for p in pts])
            return {frozenset(pair) for pair in zip(pts,pts[1:]+pts[:1])}
        face,ear,neck=map(boundary,['face','near-ear','neck'])
        high,low=face&ear,face&neck
        assert (len(high),len(low))==(7,6)
        assert len(set.union(set(),*high)&set.union(set(),*low))==1
        print(yaw,roll,nod,'joined')
