"""Check the shared contact segment, digit roots and whole-scene clearance."""
from itertools import product
from pathlib import Path
import math
import sys
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test

far,knee,(x,y)=f.LAYOUT['lap_supports']
names=['A-hand','A-thumb']+[f'A-finger-{i}' for i in range(1,5)]
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),
                    seat_depth=f.LAYOUT['seat_depth']-dx):
        p=f.build()['parts']
        palm,thumb,*digits=[p[n].grid for n in names]
        assert thumb[0]==(palm[0][0],palm[1][0])
        for i,finger in enumerate(digits):
            assert finger[0]==palm[-1][i:i+2]
        cloth=p['A-skirt-teal'].grid
        segment=tuple(cloth[f.TRAIN_BEND+i][-1] for i in (4,5))
        assert segment==(digits[0][0][0],digits[0][1][0])
        assert all(face_normal_z(*tri)>0 for n in names for tri,_,_ in p[n].faces())
        print(dx,dy,math.dist(*(v[:2] for v in segment)))
        assert test(names)
