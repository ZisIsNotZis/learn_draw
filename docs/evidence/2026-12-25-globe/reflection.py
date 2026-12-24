"""Measure corneal highlight placement independently from visibility."""
from itertools import product
from unittest.mock import patch
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inside,f

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        eyes=f.eye_parts()
        for side in ("left","right"):
            def outline(k):
                return eyes["A-"+k+"-"+side].outline
            spot=outline("glint")
            assert all(inside(outline("eye"),q) for q in spot)
            print(yaw,roll,side,len(spot),sum(inside(outline("iris"),q) for q in spot))
