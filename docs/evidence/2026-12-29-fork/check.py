"""Test whole lock triangle winding, interpenetration and projected gaps."""
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-wind'))
import flow
for turn in (f.LAYOUT['turn'],*range(26,37)):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        flow.check(scene)
        locks=[scene['parts'][k] for k in flow.names]
        for row in (660,690,720,740,760):
            rear=flow.span(locks[:-1],f.HEIGHT-row)
            front=flow.span(locks[-1:],f.HEIGHT-row)
            if rear and front:
                print(turn,row,*(round(x) for x in (*front,*rear)),round(rear[0]-front[1]),flush=True)
