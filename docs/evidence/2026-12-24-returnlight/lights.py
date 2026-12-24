"""Verify simple banks and that changing the sitter leaves both lights in place."""
from itertools import combinations
from unittest.mock import patch
from pathlib import Path
import sys
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses
rays=f.stream_lights()
for ray in rays:
    ring=[f.full(*p) for p in ray['rim']]
    assert len(set(ring))==len(ring)
    hits=[(a,b) for a,b in combinations(edges(ring),2) if crosses(a,b)]
    print(ray['name'],len(hits),hits[:1])
    assert not hits
with patch.dict(f.LAYOUT,lap_supports=tuple((x+18,y+9) for x,y in f.LAYOUT['lap_supports'])):
    assert f.stream_lights()==rays
