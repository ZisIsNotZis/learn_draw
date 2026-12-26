"""Test actual eye support on the near side including the outer lash."""
from itertools import product
from unittest.mock import patch
from pathlib import Path
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside,edges,crosses

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts=f.build()['parts']
        face=parts['A-face'].outline
        errors=[]
        for k in ('eye','lower-lid','socket','lash','upper-lid','brow'):
            ring=parts['A-'+k+'-right'].outline
            n=sum(not inside(face,p) for p in ring)
            if n or any(crosses(a,b) for a in edges(ring) for b in edges(face)):
                errors.append((k,n))
        tip=parts['A-lash-right'].outline[25]
        print(yaw,roll,round(tip.u,2),round(f.HEIGHT-tip.v,2),errors,flush=True)
        if '--strict' in sys.argv:
            assert not errors
