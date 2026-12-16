"""Vary yaw and hip placement independently. Test joint motion, not similarity."""
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z
from math import dist
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import inside

def inspect():
    parts = f.build()["parts"]
    shirt = parts["A-bodice-upper"].grid
    waist = parts["A-waist-band"]
    for side,col in (("left",0),("right",-1)):
        sleeve = parts[f"A-{side}-sleeve"]
        seat = sleeve.frame.support().local_to_world(sleeve.anchors["seat"].point)
        assert dist(seat,shirt[0][col])<1e-8
        cuff = parts[f"A-{side}-cuff"]
        for q in cuff.outline[:2]:
            pt = cuff.frame.support().local_to_world(q)
            assert min(dist(pt,sleeve.frame.support().local_to_world(v)) for v in sleeve.outline)<1e-8
    for row in (shirt[-1],parts["A-skirt-teal"].grid[0]):
        for x,y,z in row[1:-1]:
            q = f.Point(x,y)
            assert inside(waist.outline,q) and waist.frame.depth_at_plane(q)>z
    for key in ("A-bodice-upper","A-skirt-teal","A-skirt-front"):
        assert all(face_normal_z(*tri)>0 for tri,_,_ in parts[key].faces()),key
    return shirt[0],shirt[-1],parts["A-arm"].grid

base = inspect()
for delta in (-5,5):
    with patch.dict(f.LAYOUT,turn=f.LAYOUT["turn"]+delta):
        shoulder,hem,arm = inspect()
        assert shoulder != base[0] and hem != base[1] and arm[0]!=base[2][0]
    far,near,(x,y)=f.LAYOUT["lap_supports"]
    with patch.dict(f.LAYOUT,lap_supports=(far,near,(x+delta,y))):
        shoulder,hem,arm = inspect()
        assert shoulder==base[0] and hem!=base[1] and arm[-1]!=base[2][-1]
print("shoulders, waist, cuff and hip relations checked")
