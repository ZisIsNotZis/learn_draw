"""Vary the lateral turn of the skirt and the drop along the side seam."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from unittest.mock import patch
import runpy
import sys
from source.full import figure as f

folder=Path(__file__).resolve().parent.parent/"2026-12-16-hand"
far,knee,(x,y)=f.LAYOUT["lap_supports"]
failures=[]
for dx,dy in product((0,-8,8),(0,-8,8)):
    # As in the flank study, leave the back of the pelvis fixed in x.
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),
                    seat_depth=f.LAYOUT["seat_depth"]-dx):
        try:
            with redirect_stdout(StringIO()):
                runpy.run_path(str(folder/"proof.py"))
                data=runpy.run_path(str(folder/"visibility.py"))
            visible,free=data["actual"],data["clear"]
            names=["A-hand","A-thumb"]+["A-finger-"+str(i) for i in range(1,5)]
            fractions=[visible[k]/free[k] for k in names]
            print(dx,dy,"visible %",*[round(100*v) for v in fractions])
            runs=data["runs"]
            arm,hand,little=[runs[n] for n in ("A-arm-side-1","A-hand-side-1","A-finger-4-side-1")]
            assert len(arm)==len(hand)==len(little)==1
            assert arm[0][1]==hand[0][0] and hand[0][1]==little[0][0]
            assert min(fractions)>0 and min(fractions[2:])<.999
        except AssertionError as exc:
            print(dx,dy,"failed",str(exc)[:150])
            failures.append((dx,dy))
print("failed cases",failures)
if "--strict" in sys.argv:
    assert not failures
