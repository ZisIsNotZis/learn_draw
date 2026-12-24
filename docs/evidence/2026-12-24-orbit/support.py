"""Test the whole eyelid and brow, beyond the earlier globe-only checks."""
import sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import f,inside,edges,crosses
failures=[]
for yaw in (32,29,35):
    for roll in (1,-2,4):
        with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
            parts=f.build()["parts"]
            face=parts["A-face"].outline
            misses={k:sum(not inside(face,p) for p in v.outline)
                    for k,v in parts.items() if k.startswith(("A-brow-","A-lash-","A-upper-lid-"))}
            print(yaw,roll,{k:v for k,v in misses.items() if v})
            if any(misses.values()):
                failures.append((yaw,roll))
            if "--strict" in sys.argv:
                for name,part in parts.items():
                    if name.startswith(("A-eye-","A-upper-lid-","A-lash-","A-brow-")):
                        assert not any(crosses(a,b) for a in edges(part.outline)
                                       for b in edges(face)),(name,yaw,roll)
if "--strict" in sys.argv:
    assert not failures,failures
if "--negative" in sys.argv:
    assert (32,1) in failures
