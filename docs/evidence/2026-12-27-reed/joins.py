"""Turn head and shoulders independently. Test attachment, winding and clearance."""
import sys
from itertools import combinations,product
from pathlib import Path
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/name) for name in ('2026-12-26-facing','2026-12-16-gaze')]
from clearance import test
from containment import edges,crosses

def inspect():
    p=f.build()['parts']
    assert set(p)==set(f.declared_parts())
    fore=p['A-hair-underlock'].grid
    panel=p['A-hair-temple'].outline
    split=p['A-hair-puff-lock'].grid
    loop=p['A-hair-nape-loop'].grid
    assert split[0]==(fore[9][-1],fore[8][-1])
    assert loop[0]==tuple((pt.u,pt.v,.390) for pt in panel[-11:-9])
    for rows in (loop,split,fore):
        rim=[f.Point(x,y) for x,y,z in [a for a,b in rows]+[b for a,b in reversed(rows)]]
        assert not any(crosses(a,b) for a,b in combinations(edges(rim),2))
        assert all(face_normal_z(*tri)<0 for (a,b),(c,d) in zip(rows,rows[1:])
                   for tri in ((a,c,d),(a,d,b),(a,c,b),(b,c,d)))
    assert test(('A-hair-underlock','A-hair-puff-lock','A-hair-nape-loop','A-hair-back'))

for turn,welcome in product(range(26,37),(0.,1.)):
    print(turn,welcome,flush=True)
    with patch.dict(f.LAYOUT,f.attention(welcome),turn=turn):
        inspect()
