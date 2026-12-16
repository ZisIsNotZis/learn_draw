"""Check the whole flat face against the extended plane of the felt underside."""
from itertools import product
from unittest.mock import patch
from source.full import figure as f, hat
from scripts.vector_visibility import depth_plane

L = f.LAYOUT
colors = f.BRIM_TEAL, f.HAT_NAVY, f.HAT_CROWN, f.PUFF_PINK, f.HAT_UNDER
planes = {}
for roll, tilt in product((-2,0,2),repeat=2):
    parts, _ = hat.build(L["hat_center"],L["hat_radius"],L["hat_roll"]+roll,
                         L["hat_tilt"]+tilt,f.HEIGHT,colors)
    inner, outer = parts["A-hat-brim-under"].grid
    plane = depth_plane((inner[0],inner[len(inner)//4],inner[len(inner)//2]))
    a,b,c = plane
    assert all(abs(z-a*x-b*y-c)<1e-9 for x,y,z in inner+outer)
    planes[roll,tilt] = plane

cases = {}
for yaw, roll in product((29,32,35),(-2,1,4)):
    with patch.dict(L,head_turn=yaw,eye_roll=roll):
        face = f.build()["parts"]["A-face"]
        frame = face.frame.support()
        points = [frame.local_to_world(q) for q in face.outline]
        for angle,(a,b,c) in planes.items():
            # The depth difference is affine over each face triangle.
            cases[yaw,roll,*angle] = min(z-a*x-b*y-c for x,y,z in points)
print("nominal",cases[32,1,0,0],"minimum",min(cases.values()),min(cases,key=cases.get))
print("nonpositive",sum(value<=0 for value in cases.values()),"of",len(cases))
assert len(cases)==81 and min(cases.values())>0
