"""Check projected facial supports before the expensive visibility pass."""
from pathlib import Path
from unittest.mock import patch
from itertools import product
import sys,math
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside
def check():
    parts=f.head_parts((690.,460.,.30))
    face=parts['A-face'].outline
    for name,part in f.eye_parts().items():
        if not name.startswith(('A-lash-','A-upper-lid','A-lower-lid','A-socket','A-brow-','A-mouth','A-nose-plane')): continue
        assert all(inside(face,q) for q in part.outline),(name,f.LAYOUT['head_turn'],f.LAYOUT['nod'],f.LAYOUT['eye_roll'])
    print(f.LAYOUT['head_turn'],round(math.dist(f.orbit(-1),f.orbit(1)),1))
for step in range(17):
    with patch.dict(f.LAYOUT,f.respond(step/16)): check()
for turn,nod,roll in product(range(29,50),(6,12,18),(-7,-2,5)):
    with patch.dict(f.LAYOUT,head_turn=turn,nod=nod,eye_roll=roll):check()
