"""Probe the sleeve seam and shirt clearance while varying the rib cage turn."""
from pathlib import Path
import sys
from unittest.mock import patch
from math import dist,atan2,degrees
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-24-rib"))
from section import measure,f

def world(part):
    return [part.frame.support().local_to_world(q) for q in part.outline]

for turn in range(26,37):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        parts=scene["parts"]
        grid=parts["A-bodice-upper"].grid
        top,bottom=[tuple((a+b)/2 for a,b in zip(row[0],row[-1]))
                    for row in (grid[0],grid[-1])]
        for side in ("left","right"):
            cap=world(parts["A-"+side+"-sleeve"])
            for p in world(parts["A-"+side+"-cuff"])[:2]:
                assert min(dist(p,q) for q in cap)<1e-8
        fixed=("A-bodice-upper","A-waist-band","A-right-sleeve","A-arm",
               "A-left-cuff","A-far-arm","A-face","A-skirt-front","A-hand")
        frozen=[tuple(parts[name].faces()) if hasattr(parts[name],"faces") else world(parts[name]) for name in fixed]
        angle=degrees(atan2(top[0]-bottom[0],top[1]-bottom[1]))
        print(turn,round(angle,2),sha256(repr(frozen).encode()).hexdigest(),flush=True)
        hits=measure(turn,allow_split=True)["hits"]
        negative=sys.argv[1] in ("farpuff","puffroll")
        expected={"A-left-sleeve":5} if negative and turn==36 else {}
        assert hits==expected,(turn,hits)
        pin=parts["A-bow-ribbon"].anchors["pin"][0]
        for side in ("left","right"):
            assert min(dist(q,pin) for q in world(parts["A-collar-"+side]))<1e-8
