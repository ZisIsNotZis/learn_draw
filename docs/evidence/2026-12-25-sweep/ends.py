"""Is the free end projected beyond the covering fan, or buried underneath?"""
from pathlib import Path
from itertools import product
from unittest.mock import patch
import sys
from source.full import figure as f
from scripts.articulated_construction import Point
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts=f.build()['parts']
        fan=parts['A-hair-bangs'].outline
        rows=parts['A-hair-brow-sweep'].grid
        def mid(row):
            return Point(*(sum(values)/len(values) for values in list(zip(*row))[:2]))
        assert all(inside(fan,Point(x,y)) for x,y,z in rows[0])
        visible=[i for i,r in enumerate(rows) if not inside(fan,mid(r))]
        print(yaw,roll,visible)
