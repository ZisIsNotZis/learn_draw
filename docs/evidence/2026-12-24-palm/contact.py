"""Check that partial cover still leaves the outside wrist contour connected."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from unittest.mock import patch
import runpy
from source.full import figure as f

folder=Path(__file__).resolve().parents[1]/"2026-12-16-hand"
far,knee,(x,y)=f.LAYOUT["lap_supports"]
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),
                    seat_depth=f.LAYOUT["seat_depth"]-dx):
        with redirect_stdout(StringIO()):
            runpy.run_path(str(folder/"proof.py"))
            data=runpy.run_path(str(folder/"visibility.py"))
        visible,free=data["actual"],data["clear"]
        arm,hand,little=(data["runs"][key] for key in
                         ("A-arm-side-1","A-hand-side-1","A-finger-4-side-1"))
        assert len(hand)==len(little)==1
        assert arm[-1][1]==hand[0][0] and hand[0][1]==little[0][0]
        assert 0<visible["A-hand"]<free["A-hand"]
        assert visible["A-finger-4"]>0
        keys=["A-hand","A-thumb"]+[f"A-finger-{i}" for i in range(1,5)]
        print(dx,dy,*[round(100*visible[k]/free[k]) for k in keys],flush=True)
