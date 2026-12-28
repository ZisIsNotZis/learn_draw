"""Collect all bad outlines in the extended range before depth resolution."""
from source.full import figure as f
from scripts.articulated_construction import triangulate_polygon
from unittest.mock import patch
from itertools import product
for yaw,pitch,roll in product((32,39,42,46,49),(12,18),(-7,-2,5)):
    with patch.dict(f.LAYOUT,head_turn=yaw,nod=pitch,eye_roll=roll):
        bad=[]
        for k,v in f.build()['parts'].items():
            if not hasattr(v,'component'):continue
            try:triangulate_polygon(v.component().outline)
            except ValueError:bad.append(k)
        print(yaw,pitch,roll,*bad,flush=True)
