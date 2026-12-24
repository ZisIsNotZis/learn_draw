"""Verify the hanging loop and the sewn edge by vertex identity across hip poses."""
from itertools import product
from unittest.mock import patch
from source.full import figure as f
import json,sys
from pathlib import Path
far,knee,(x,y)=f.LAYOUT['lap_supports']
data=[]
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        scene=f.build()['parts']
        band=scene['A-underskirt'].grid
        apron=scene['A-skirt-front'].grid
        assert apron[-1]==band[0]
        data.append({name:scene[name].grid for name in ('A-underskirt','A-skirt-front','A-skirt-teal','A-arm','A-hand')})
file=Path(sys.argv[1])
if len(sys.argv)==2:
    file.write_text(json.dumps(data))
else:
    import numpy as np
    count=0
    for before,after in zip(json.loads(file.read_text()),data,strict=True):
        for name,grid in before.items():
            a=np.asarray(grid)
            b=np.asarray(after[name])
            assert np.array_equal(a[...,[0,2]],b[...,[0,2]])
            if name in ('A-hand','A-arm') or (name=='A-skirt-teal' and sys.argv[2]!='saddle'):
                assert np.array_equal(a,b)
            if name=='A-underskirt':
                assert np.array_equal(a[:,:42],b[:,:42])
                count+=a[:,:42].size//3
            assert (b[...,1]>=a[...,1]).all()
    print(sys.argv[2],count,'fixed facing vertices across nine poses')
