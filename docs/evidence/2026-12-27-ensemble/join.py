"""Check the wide fan at the wind handoff and every ink support."""
from itertools import product,combinations
from pathlib import Path
from unittest.mock import patch
import math
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import edges,crosses
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from scripts.articulated_construction import triangulate_polygon

for light in f.stream_lights():
    rim=[f.Point(*p) for p in light['rim']]
    assert not any(crosses(e,h) for e,h in combinations(edges(rim),2)),light['name']
    assert len(triangulate_polygon(rim))==len(rim)-2
for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll,nod=nod):
        scene=f.build()
        hair={k[7:]:v for k,v in scene['parts'].items() if k.startswith('A-hair-')}
        wave=hair['streamer'].grid
        for key in ('fall-left','fall-left-shade','streamer','loop','wisp'):
            panel=hair[key]
            assert all(face_normal_z(*t)<0 for t,_,_ in panel.faces()),key
        assert wave[0][:2]==hair['fall-left'].grid[-1]
        assert wave[0][1:]==hair['fall-left-shade'].grid[-1]
        assert wave[-1][:2]==hair['loop'].grid[0]
        assert wave[-1][1:]==hair['wisp'].grid[0]
        # Pressure can follow a planar edge as well as a sheet mark.
        marks={k:points for k,_,_,_,points in assemble_full.mark_geometry(scene)}
        for key,v in scene['pressure'].items():
            assert len(v)==len(marks[key]) and all(math.isfinite(x) for p in v for x in p),key
        print(yaw,roll,nod,len(scene['pressure']))
