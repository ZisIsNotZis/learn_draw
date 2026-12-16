"""Projected clearance between fringe and upper chain of the outer welt."""
from itertools import product,combinations
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import hat
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import f,crosses,edges
L = f.LAYOUT
colors = f.BRIM_TEAL, f.HAT_NAVY, f.HAT_CROWN, f.PUFF_PINK, f.HAT_UNDER


def clearance(ring,point):
    x,y = point.u,f.HEIGHT-point.v
    # The near arc of the convex polygon is a convex function of x
    # in screen coordinates. The minimum gap on a segment is at an end.
    return y-min(f.HEIGHT-a[1]-(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
                 for a,b in zip(ring,ring[1:]) if min(a[0],b[0])<=x<max(a[0],b[0]))


rims = {}
for roll,tilt in product((-2,0,2),repeat=2):
    parts,_ = hat.build(L["hat_center"],L["hat_radius"],L["hat_roll"]+roll,
                        L["hat_tilt"]+tilt,f.HEIGHT,colors)
    rims[roll,tilt] = parts["A-hat-binding"].grid[0]
gaps = {}
for yaw,roll,turn in product((29,32,35),(-2,1,4),(-5,0,5)):
    with patch.dict(L,head_turn=yaw,eye_roll=roll,turn=L["turn"]+turn):
        for angles,rim in rims.items():
            with patch.dict(L,hat_roll=L["hat_roll"]+angles[0],hat_tilt=L["hat_tilt"]+angles[1]):
                ring = f.fringe(L["bangs_anchors"],depth=L["bang_depth"])
            assert not any(crosses(a,b) for a,b in combinations(edges(ring),2)),(yaw,roll,turn,angles)
            gaps[yaw,roll,turn,*angles] = min(clearance(rim,q) for q in ring)
print("nominal",gaps[32,1,0,0,0],"worst",min(gaps.values()),min(gaps,key=gaps.get))
print("over welt",sum(v<0 for v in gaps.values()),"of",len(gaps))
assert gaps[32,1,0,0,0]>0
if "--strict" in sys.argv:
    assert len(gaps)==243 and min(gaps.values())>0
