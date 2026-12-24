"""Verify the two poses differ only above the far turn on the cream facing."""
from importlib.util import module_from_spec, spec_from_file_location
import sys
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
key="A-fold-cream"
for dx,dy in product((-12,-6,0,6,12),(-8,0,8)):
    poses=[]
    for model in models:
        with patch.dict(model.LAYOUT,lap_supports=(far,(x+dx,y+dy),hip)):
            parts=model.lower_parts()
            poses.append({k:t.grid for k,t in parts.items()})
    old,new=poses
    assert old.keys()==new.keys()
    assert {k for k in old if old[k]!=new[k]}=={key}
    f=models[0]
    assert old[key][:f.TRAIN_BEND+1]==new[key][:f.TRAIN_BEND+1]
    assert old[key][f.far_row():]==new[key][f.far_row():]
    assert all(a[0]==b[0] for a,b in zip(old[key],new[key],strict=True))
    print(dx,dy,"same supports, rim and return")
