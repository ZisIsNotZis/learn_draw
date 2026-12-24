"""Test the wrist seam separately from the lock's interruption at the elbow."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from unittest.mock import patch
import runpy
from source.full import figure as f
from source.lines import Occluders, visible_runs_of_mark

folder=Path(__file__).resolve().parents[1]/"2026-12-16-hand"
far,knee,(x,y)=f.LAYOUT["lap_supports"]
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),
                    seat_depth=f.LAYOUT["seat_depth"]-dx):
        with redirect_stdout(StringIO()):
            runpy.run_path(str(folder/"proof.py"))
            data=runpy.run_path(str(folder/"visibility.py"))
        visible,free=data["actual"],data["clear"]
        digits=[f"A-finger-{i}" for i in range(1,5)]
        assert all(visible[k]>0 for k in digits+["A-hand","A-thumb"])
        assert any(visible[k]<.999*free[k] for k in digits)
        arm,hand,little=(data["runs"][key] for key in
                         ("A-arm-side-1","A-hand-side-1","A-finger-4-side-1"))
        assert len(hand)==len(little)==1
        assert arm[-1][1]==hand[0][0] and hand[0][1]==little[0][0]
        scene=data["scene"]
        line=next(points for key,_,_,_,points in data["assemble_full"].mark_geometry(scene)
                  if key=="A-arm-side-1")
        clear=Occluders([item for item in data["faces"] if item[2]!="A-hair-underlock"])
        unmasked=visible_runs_of_mark(line,clear)
        assert len(unmasked)==1
        print(dx,dy,len(arm),len(unmasked),flush=True)
