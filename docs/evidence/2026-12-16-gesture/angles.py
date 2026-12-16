"""Local transfer probes. Count boundary failures rather than assume generality."""
from pathlib import Path
import sys
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import f,inside,inspect,crosses,edges
from itertools import combinations
from source.full import assemble_full
for yaw in (29,32,35):
    for roll in (-9,-7,-5):
        with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
            scene = f.build()
            parts = scene["parts"]
            assemble_full.scene_faces(scene)
            errors = inspect(parts)
            fringe = parts["A-hair-bangs"].outline
            for name,p in parts.items():
                if name.startswith(("A-eye-","A-lash-")):
                    if (any(inside(fringe,q) for q in p.outline) or
                            any(crosses(a,b) for a in edges(p.outline) for b in edges(fringe))):
                        errors[name+" vs fringe"] = True
                    assert not any(crosses(a,b) for a,b in combinations(edges(p.outline),2))
            print(yaw,roll,errors)
            if (yaw,roll)==(32,-7):
                assert not errors
