"""Test curl orientation and the optional ear attachment under head motion."""
from itertools import product, combinations
from pathlib import Path
import sys
from unittest.mock import patch
from source.parts.frames import face_normal_z
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import f, inside, edges, crosses, inspect


def world(part):
    return {part.frame.support().local_to_world(v) for v in part.outline}


for yaw,roll in product((29,32,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts=f.build()["parts"]
        assert not inspect(parts)
        grid=parts["A-hair-lock-right"].grid
        mid=[f.Point(*[(a+b)/2 for a,b in zip(*row)][:2]) for row in grid]
        assert inside(parts["A-hair-bangs"].outline,mid[0])
        assert all(a.v>b.v for a,b in zip(mid,mid[1:]))
        directions=[a.u<b.u for a,b in zip(mid,mid[1:])]
        turns=[i for i,(a,b) in enumerate(zip(directions,directions[1:]),1) if a!=b]
        assert len(turns)>=3,turns
        for (a,b),(c,d) in zip(grid,grid[1:]):
            assert min(face_normal_z(*tri) for tri in ((a,b,c),(c,b,d),(a,b,d),(a,d,c)))>0
        if "A-near-ear" in parts:
            ear=parts["A-near-ear"]
            assert len(world(ear)&world(parts["A-face"]))==8
            assert len(world(ear)&world(parts["A-neck"]))==1
            assert not any(crosses(a,b) for a,b in combinations(edges(ear.outline),2))
            for name in ("A-face","A-neck"):
                assert not any(crosses(a,b) for a,b in product(edges(ear.outline),edges(parts[name].outline)))
        print(yaw,roll,turns)
