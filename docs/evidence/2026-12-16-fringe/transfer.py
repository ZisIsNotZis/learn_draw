"""Check the isolation and topology of the orbit-relative haircut."""
import hashlib
from itertools import combinations,product
from pathlib import Path
import sys
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import f,inspect,inside,crosses,edges
from source.full import assemble_full

def other_surfaces(scene):
    return [face for face in assemble_full.scene_faces(scene) if face[2]!="A-hair-bangs"]

print("non-fringe",hashlib.sha256(repr(other_surfaces(f.build())).encode()).hexdigest())
shapes=set()
for yaw,roll in product((29,32,35),(-9,-7,-5)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        parts=f.build()["parts"]
        hair=parts["A-hair-bangs"].outline
        shapes.add(tuple((q.u,q.v) for q in hair))
        assert not inspect(parts)
        assert not any(crosses(a,b) for a,b in combinations(edges(hair),2))
        blocked=[]
        for name,part in parts.items():
            if not name.startswith(("A-eye-","A-lash-")): continue
            ring=part.outline
            if (any(inside(hair,q) for q in ring) or any(inside(ring,q) for q in hair)
                    or any(crosses(a,b) for a,b in product(edges(hair),edges(ring)))):
                blocked.append(name)
        if blocked: print(yaw,roll,blocked)
        if "--attached" in sys.argv: assert not blocked
print("distinct contours",len(shapes))
if "--attached" in sys.argv: assert len(shapes)==9
