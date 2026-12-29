"""Validate both banks on the moving head, including the temple cleft."""
from itertools import product,combinations
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
from scripts.articulated_construction import triangulate_polygon
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses
for turn,nod,roll in product((29,39,49),(6,12,18),(-7,-2,5)):
    with patch.dict(f.LAYOUT,head_turn=turn,nod=nod,eye_roll=roll):
        l=f.LAYOUT
        for ring in f.fringe(l['bangs_anchors'],teeth=l['bang_teeth'],depth=l['bang_depth']):
            assert not any(crosses(a,b) for a,b in combinations(edges(ring),2)),(turn,nod,roll)
            triangulate_polygon(ring)
        print(turn,nod,roll)
