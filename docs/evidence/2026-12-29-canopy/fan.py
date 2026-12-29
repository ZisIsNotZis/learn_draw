from source.full import figure as f
from source.parts.frames import face_normal_z
from unittest.mock import patch
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside
for i in range(9):
    with patch.dict(f.LAYOUT,f.respond(i/8)):
        s=f.build()['parts']
        front=s['A-hair-bangs'].outline
        for name in ('fall-left','fall-left-shade','lock-left','streamer','curl-left'):
            part=s['A-hair-'+name]
            assert all(face_normal_z(*t)<0 for t,_,_ in part.faces()),(i,name)
            if name.startswith('fall') or name=='lock-left':
                assert all(inside(front,f.Point(x,y)) for x,y,z in part.grid[0]),(i,name)
        assert s['A-hair-fall-left'].grid[-1]==s['A-hair-streamer'].grid[0][:2]
