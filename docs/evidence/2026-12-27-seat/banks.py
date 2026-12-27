"""Test the puff and hanging forelock throughout the chest turn."""
from itertools import combinations
from unittest.mock import patch
from pathlib import Path
import sys
from source.full import figure as f
from source.parts.frames import face_normal_z
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses

def inspect():
    parts=f.build()['parts']
    rows=parts['A-hair-underlock'].grid
    bank=[f.Point(x,y) for x,y,z in [a for a,b in rows]+[b for a,b in reversed(rows)]]
    assert not any(crosses(a,b) for a,b in combinations(edges(bank),2))
    for side in ('left','right'):
        panel=parts['A-'+side+'-sleeve']
        assert not any(crosses(a,b) for a,b in combinations(edges(panel.outline),2)),side
    normals=[face_normal_z(*tri) for (a,b),(c,d) in zip(rows,rows[1:])
             for tri in ((a,c,d),(a,d,b),(a,c,b),(b,c,d))]
    print(turn,min(normals),max(normals))
    assert min(normals)*max(normals)>0

for turn in range(26,37):
  for welcome in (0.,1.):
    with patch.dict(f.LAYOUT,f.attention(welcome),turn=turn):
        inspect()
