"""Check actual performance samples in addition to Pitch's angle grid."""
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-28-pitch'))
from validate import inspect
for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        pose=tuple(f.LAYOUT[k] for k in ('head_turn','nod','eye_roll'))
        _,faults=inspect(pose)
        print(pose,faults)
        assert not faults
