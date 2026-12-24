"""Measure lid contour in the fixed head frame and test its two banks."""
import sys
from itertools import combinations, product
from pathlib import Path
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import crosses, edges, inside, inspect

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        p=f.build()['parts']
        assert not inspect(p)
        fringe=p['A-hair-bangs'].outline
        for side in ('left','right'):
            lash=p['A-lash-'+side].outline
            lid=p['A-upper-lid-'+side].outline
            iris=p['A-iris-'+side].outline
            assert lid[:25]==lash[:25]
            for ring in (lash,lid,iris):
                assert not any(crosses(a,b) for a,b in combinations(edges(ring),2)), (yaw,roll,side)
            assert not any(crosses(a,b) for a,b in product(edges(fringe),edges(lash))), (yaw,roll,side)
            assert any(inside(lash,v) or inside(lid,v) for v in iris), (yaw,roll,side)
            def coords(v):
                return round(v.u,1),round(f.HEIGHT-v.v,1)
            bank=lash[:25]
            print(yaw,roll,side,*map(coords,(bank[0],bank[6],bank[12],bank[18],bank[-1],
                                            max(lash,key=lambda v:v.v))))
