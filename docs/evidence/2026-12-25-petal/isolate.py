"""Ensure both tapered poses change only the free facing, with the same outer turn."""
from importlib.util import module_from_spec, spec_from_file_location
import sys
from math import dist
from unittest.mock import patch

def load(i, path):
    spec = spec_from_file_location(f"source.full.variant{i}", path)
    mod = module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod

from itertools import product

models=[load(i,path) for i,path in enumerate(sys.argv[1:])]
far,(x,y),hip=models[0].LAYOUT["lap_supports"]
key="A-underskirt"
for dx,dy in product((-12,-6,0,6,12),(-8,0,8)):
    poses=[]
    for model in models:
        with patch.dict(model.LAYOUT,lap_supports=(far,(x+dx,y+dy),hip)):
            parts=model.lower_parts()
            poses.append({k:t.grid for k,t in parts.items()})
    wide,short,rolled=poses
    for pose in (short,rolled):
        assert pose.keys()==wide.keys()
        assert {k for k in pose if pose[k]!=wide[k]}=={key}
        assert pose[key][0]==wide[key][0]
        for row,old in zip(pose[key],wide[key],strict=True):
            for j,(a,b) in enumerate(zip(row,old,strict=True)):
                assert a[2]==b[2]
                if not models[0].APRON_KNEE<j/64<models[0].APRON_LOOP:
                    assert a==b
    assert short[key][:9]==rolled[key][:9]
    print(dx,dy,"return span before/after",*[round(dist(p[key][8][26][:2],p[key][-1][26][:2]),2)
                                            for p in (short,rolled)])
