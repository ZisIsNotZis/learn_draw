"""Test facial support and isolate eyelid motion on the same seated portrait."""
from itertools import product,combinations
from pathlib import Path
from unittest.mock import patch
from source.full import figure as f
from source.parts.frames import face_normal_z
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import inside,crosses,edges

def vertices(t):
    if hasattr(t,'grid'):
        return t.grid
    frame=t.frame.support()
    return tuple(frame.local_to_world(p) for p in t.outline)

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        parts=scene['parts']
        face=parts['A-face'].outline
        geometry={k:vertices(t) for k,t in parts.items()}
        assert len(set(geometry['A-neck'])&set(geometry['A-face']))==7
        assert all(face_normal_z(*t)>0 for t,_,_ in parts['A-hair-back'].faces())
        for k,t in parts.items():
            onface=k.startswith(('A-lower-lid-','A-socket-','A-upper-lid-','A-brow-','A-lash-','A-mouth'))
            if onface:
                assert all(inside(face,q) for q in t.outline),(yaw,roll,k)
                assert not any(crosses(e,h) for e in edges(face) for h in edges(t.outline)),k
            if onface or k in ('A-face','A-neck'):
                assert not any(crosses(e,h) for e,h in combinations(edges(t.outline),2)),(yaw,roll,k)
        print(yaw,roll,f.facial_axis()[1:3],f.orbit(-1),f.orbit(1))
