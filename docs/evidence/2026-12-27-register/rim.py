"""Verify the compressed crest against the actual welt under hat motion."""
from itertools import product, combinations
from unittest.mock import patch
from pathlib import Path
import math
import sys
from source.full import figure as f,hat
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import conflicts
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses

for roll,tilt in product((32,34,36),(71,73,75)):
    with patch.dict(f.LAYOUT,hat_roll=roll,hat_tilt=tilt):
        scene=f.build()
        parts=scene['parts']
        profile=parts['A-hair-bangs'].outline
        outer=parts['A-hat-brim-under'].grid[-1]
        mid=3*hat.COUNT//4
        distance=max(min(math.dist((p.u,p.v),(x,y)) for p in profile)
                     for x,y,z in outer[mid-5:mid+5])
        assert distance<1e-8
        for key in ('A-hair-bangs','A-hair-temple'):
            rim=parts[key].outline
            assert not any(crosses(a,b) for a,b in combinations(edges(rim),2)),key
        hits=conflicts(scene)
        print(roll,tilt,distance,hits,flush=True)
        assert not hits
