"""Check face attachment, including the shared vault boundary."""
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inside, edges, crosses

for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        scene=f.build()
        face=scene["parts"]["A-face"].outline
        for name,part in scene["parts"].items():
            if name.startswith(("A-brow-","A-eye-","A-lash-","A-upper-lid-")):
                assert all(p in face or inside(face,p) for p in part.outline),name
                assert not any(crosses(a,b) for a in edges(part.outline)
                               for b in edges(face)),name
        count=0
        for name,owner,_,points,_ in scene["sheet_marks"]:
            if name.startswith("A-lash-flick-"):
                a,b=(f.Point(x,y) for x,y,z in points)
                assert a in scene["parts"][owner].outline and inside(face,b),name
                count+=1
        assert count==4
