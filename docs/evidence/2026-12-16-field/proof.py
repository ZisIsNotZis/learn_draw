"""Test the actual closed paths, including both banks of each bend."""
from source.full import figure
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import crosses

for name,ring,_ in figure.field():
    edges = list(zip(ring,ring[1:]+ring[:1]))
    assert all(a!=b for a,b in edges)
    assert not any(crosses(a,b) for a,b in combinations(edges,2)),name
    if name.endswith("turn"):
        assert max(ring[0].u,ring[-1].u)<0
    if name.endswith(("foam","return")):
        assert max(ring[0].u,ring[-1].u)<0
        assert min(ring[80].u,ring[81].u)>figure.WIDTH
    print(name,"simple boundary",len(edges))
