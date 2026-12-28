"""A real contact also cuts the skirt if lowered by one small depth step."""
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import conflicts,intersect,bbox,overlaps,depth_plane

for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        scene = f.build()
        parts = scene['parts']
        assert not conflicts(scene)
        skin = [t for t,_,_ in parts['A-finger-1'].faces()]
        box = bbox([p for t in skin for p in t])
        apron = [t for t,_,_ in parts['A-skirt-front'].faces() if overlaps(box,bbox(t))]
        def cuts(delta):
            for tri in apron:
                plane = depth_plane(tri)
                if plane and any(intersect([(x,y,z+delta) for x,y,z in face],tri,plane)
                                 for face in skin if overlaps(bbox(face),bbox(tri))):
                    return True
            return False
        assert not cuts(0) and cuts(-.0001)
        print(step,f.LAYOUT['hat_roll'],f.arm_chain()[2],flush=True)
