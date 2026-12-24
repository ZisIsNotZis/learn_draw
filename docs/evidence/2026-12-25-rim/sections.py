"""Anatomical attachment and exposed intervals. Coordinates are native, y down."""
from source.full import figure as f
from unittest.mock import patch
from itertools import product
from math import dist
import sys
for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts=f.eye_parts()
        for side in ('left','right'):
            def ring(name):
                return [(p.u,f.HEIGHT-p.v) for p in parts['A-'+name+'-'+side].outline]
            eye,lash=ring('eye'),ring('lash')
            nasal,temporal=(0,36) if side=='left' else (36,0)
            gaps=[dist(eye[k],lash[i]) for k,i in ((nasal,0),(temporal,24))]
            # The skin returns and eye share the same 37 points below the iris.
            assert ring('lower-lid')[:37]==eye[:37]
            assert ring('socket')[:37]==eye[36:]+eye[:1]
            if '--joined' in sys.argv:
                assert max(gaps)<1e-7,(yaw,roll,side,gaps)
            print(yaw,roll,side,*(round(g,3) for g in gaps))
