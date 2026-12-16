"""Verify a single screen layer traverses the whole scene, independent of pose."""
from source.full import figure as f
from unittest.mock import patch
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import crosses,edges
ray, = f.build()["lights"]
points = [f.full(*q) for q in ray["rim"]]
assert not any(crosses(a,b) for a,b in combinations(edges(points),2))
with patch.dict(f.LAYOUT,lap_supports=tuple((x+18,y+9) for x,y in f.LAYOUT["lap_supports"])):
    assert f.build()["lights"]==(ray,)
print("independent light field")
