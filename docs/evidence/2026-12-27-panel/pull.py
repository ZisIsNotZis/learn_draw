"""Probe the grip crease on the actual material under nine placements."""
from itertools import product
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.lines import Occluders, densify, visible_runs_of_mark
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
from clearance import test

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        s=f.build()
        train=s['parts']['A-skirt-teal']
        mark=next(line for key,_,_,line,_ in s['sheet_marks'] if key=='A-skirt-valley-grip')
        assert mark[0]==s['parts']['A-finger-1'].grid[1][0]
        end=f.GRIP_ROOT+f.GRIP_FALL
        assert mark[-1]==train.grid[end][int(f.grip_rail(end))]
        assert f.grip_hollow(f.GRIP_ROOT,f.TRAIN_COLS)==0
        assert all(f.grip_hollow(i,f.TRAIN_COLS)==0 for i in range(len(train.grid)))
        with patch.object(f,'grip_hollow',lambda i,j:0.):
            flat=f.lower_parts()['A-skirt-teal']
        for i,row in enumerate(train.grid):
            for j,(u,v,z) in enumerate(row):
                a,b,c=flat.grid[i][j]
                assert (a,b)==(u,v)
                assert abs(c-z-.012*f.grip_hollow(i,j))<1e-10
        assert visible_runs_of_mark(mark,Occluders(assemble_full.scene_faces(s)))==((0,len(densify(mark))-1),)
        assert test(('A-hand','A-thumb','A-finger-1','A-skirt-teal'))
        print(dx,dy,tuple(round(q,2) for q in mark[-1]),flush=True)
