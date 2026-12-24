"""Compare depth visibility of the fill and ink at each strand root."""
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.lines import Occluders, DEPTH_TOLERANCE
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside,edges,crosses

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        parts=scene['parts']
        faces=assemble_full.scene_faces(scene)
        cover=parts['A-hair-bangs']
        front=Occluders([face for face in faces if face[2]==cover.name])
        z=cover.frame.support().local_to_world(cover.outline[0])[2]
        for name in sorted(k for k in parts if k.startswith('A-hair-brow-')):
            root=parts[name].grid[0]
            ends=tuple(f.Point(x,y) for x,y,_ in root)
            assert all(inside(cover.outline,a) for a in ends)
            assert not any(crosses(ends,e) for e in edges(cover.outline))
            gap=z-root[0][2]
            # Test actual mark points, including the original tolerance boundary.
            samples=[points[0] for _,owner,_,_,points in assemble_full.mark_geometry(scene)
                     if owner==name]
            assert set(samples)==set(root)
            hidden=sum(front.occluded(*p) for p in samples)
            print(yaw,roll,name,round(gap,6),hidden)
            if '--strict' in sys.argv:
                assert gap>DEPTH_TOLERANCE and hidden==2
