"""The forearm may turn. No hand station should move relative to the skirt."""
import sys
from importlib.util import module_from_spec,spec_from_file_location
from itertools import product
from unittest.mock import patch
from source.full import figure as f

spec=spec_from_file_location('source.full.old_reach',sys.argv[1])
base=module_from_spec(spec)
sys.modules[spec.name]=base
spec.loader.exec_module(base)

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((-8,0,8),repeat=2):
    pose=dict(lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx)
    with patch.dict(base.LAYOUT,pose),patch.dict(f.LAYOUT,pose):
        old,new=(model.build()['parts'] for model in (base,f))
        assert old['A-arm'].grid[2]!=new['A-arm'].grid[2]
        for key in ('A-hand','A-thumb','A-skirt-teal',*(f'A-finger-{i}' for i in range(1,5))):
            assert old[key].grid==new[key].grid,(dx,dy,key)
