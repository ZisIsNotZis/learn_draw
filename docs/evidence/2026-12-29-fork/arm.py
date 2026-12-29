"""The cuff lock need not interrupt a visible arm. Check endpoints and full visibility."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from itertools import product
import runpy
from source.full import figure as f
hand=Path(__file__).resolve().parents[1]/'2026-12-16-hand'
far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        with redirect_stdout(StringIO()):
            runpy.run_path(str(hand/'proof.py'))
            data=runpy.run_path(str(hand/'visibility.py'))
        arm,palm,little=[data['runs'][n] for n in ('A-arm-side-1','A-hand-side-1','A-finger-4-side-1')]
        path=next(pts for key,_,_,_,pts in data['assemble_full'].mark_geometry(data['scene']) if key=='A-arm-side-1')
        samples=data['densify'](path)
        bare=data["Occluders"]([t for t in data["faces"] if t[2]!="A-hair-underlock"])
        (lo,hi),=data["visible_runs_of_mark"](path,bare)
        print(dx,dy,len(arm),lo,hi,flush=True)
        assert len(arm)==len(palm)==len(little)==1
        assert arm[0][0]==samples[lo] and arm[-1][1]==samples[hi]
        assert arm[-1][1]==palm[0][0] and palm[0][1]==little[0][0]
        assert all(data['actual'][k]>0 for k in ['A-hand','A-thumb']+['A-finger-'+str(i) for i in range(1,5)])
