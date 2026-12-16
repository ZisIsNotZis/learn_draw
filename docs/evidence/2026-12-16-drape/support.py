"""Verify the settled material and the arm that disappears behind it."""
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.lines import Occluders,visible_runs_of_mark
import math

far,near,hip=f.LAYOUT["lap_supports"]
for i in range(3):
    for move in (-8,0,8):
        supports=[far,near,hip]
        x,y=supports[i]
        supports[i]=(x,y+move)
        with patch.dict(f.LAYOUT,lap_supports=supports):
            a,b,c=supports
            for x,y in supports:
                t=(x-a[0])/(c[0]-a[0])
                sample=f.settle(f.lap_point(1,t))
                assert math.dist(sample[:2],(x,f.HEIGHT-y))<1e-7
            for j in range(33):
                p=f.lap_point(0,j/32)
                assert p==f.settle(p)
scene=f.build()
end=scene["parts"]["A-far-arm"].grid[-1]
cloth=f.lower_parts()
occluders=Occluders([tri for tri in assemble_full.scene_faces(scene) if tri[2] in cloth])
assert not visible_runs_of_mark(end,occluders)
print("Knees, hip and belt fixed. Distal edge of far arm hidden by cloth.")
