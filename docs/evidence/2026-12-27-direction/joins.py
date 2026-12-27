"""The cheek must stay joined to the throat and both collar leaves to the pin."""
from itertools import product, combinations
from unittest.mock import patch
from pathlib import Path
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses

def inspect():
    scene=f.build()
    p=scene['parts']
    rings=[p['A-'+name].outline for name in ('face','neck','collar-left','collar-right')]
    for ring in rings:
        assert not any(crosses(a,b) for a,b in combinations(edges(ring),2))
    face,neck,left,right=rings
    def vertices(ring):
        return {(v.u,v.v) for v in ring}
    shared=vertices(face)&vertices(neck)
    assert len(shared)>=3
    assert left[0]==right[0] and left[-1]==right[-1]
    assert not any(crosses(a,b) for a in edges(left) for b in edges(right))
    paths={key:line for key,_,_,line,_ in scene['sheet_marks']}
    assert paths['A-skirt-bias'][-1]==paths['A-skirt-bias-return'][0]
    print(yaw,roll,nod,len(shared),flush=True)

for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        inspect()
