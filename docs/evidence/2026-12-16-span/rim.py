"""Check the projected seam and the ink handoff at the far turn."""
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.lines import Occluders, visible_runs_of_mark, densify

base = f.LAYOUT['lap_supports']
for index in range(3):
    for delta in (-8,0,8):
        supports = list(base)
        x,y = supports[index]
        supports[index] = x,y+delta
        with patch.dict(f.LAYOUT,lap_supports=supports):
            parts = f.lower_parts()
            far = parts['A-fold-cream'].grid
            roll = parts['A-far-reverse'].grid
            for a,b in zip(far[-len(roll):],roll,strict=True):
                assert a[0][:2] == b[0][:2]
                assert b[0][2] > a[0][2]
scene = f.build()
mesh = Occluders(assemble_full.scene_faces(scene))
rim = tuple(row[0] for row in scene['parts']['A-fold-cream'].grid)
back = tuple(row[0] for row in scene['parts']['A-far-reverse'].grid)
runs = visible_runs_of_mark(rim,mesh)
assert len(runs)==2
assert visible_runs_of_mark(back,mesh)==((0,len(densify(back))-1),)
last = densify(rim)[runs[-1][-1]]
from math import dist
gap = dist(last[:2],back[0][:2])
print('front runs',runs,'back samples',len(densify(back)),'handoff distance',gap)
assert gap <= f.LINE_POLICY['free_edge'][1]
