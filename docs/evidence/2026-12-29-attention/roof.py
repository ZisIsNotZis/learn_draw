"""Check the skin return against the sclera and verify independent motions."""
from source.full import figure as f
import sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside,edges,crosses
from itertools import combinations,product
for step in range(9):
    pose=f.respond(step/8)
    for closing,dropping in product((0,1),repeat=2):
        with patch.dict(f.LAYOUT,pose):
            f.LAYOUT['lid_closure']+=closing*.35*(1-step/8)
            f.LAYOUT['gaze_drop']+=dropping*.25*(1-step/8)
            p=f.eye_parts()
            for side in ('left','right'):
                def ring(k):return p['A-'+k+'-'+side].outline
                roof=ring('upper-lid')[25:]
                assert not any(inside(ring('eye'),q) for q in roof),(step,side)
                assert not any(crosses(a,b) for a in zip(roof,roof[1:]) for b in edges(ring('eye'))),(step,side)
                for k in ('lash','upper-lid'):
                    assert not any(crosses(a,b) for a,b in combinations(edges(ring(k)),2)),(k,step,side)
