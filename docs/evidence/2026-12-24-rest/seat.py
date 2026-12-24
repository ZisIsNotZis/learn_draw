"""Check the lip seam against the projected sagittal landmarks."""
from itertools import product
from math import dist,atan2,degrees
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-gaze"))
from containment import inside
from source.lines import Occluders
from source.full import assemble_full

for turn,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
    with patch.dict(f.LAYOUT,head_turn=turn,eye_roll=roll,nod=nod):
        scene=f.build()
        mouth=scene["parts"]["A-mouth"]
        face=scene["parts"]["A-face"]
        ring=mouth.outline
        assert all(inside(face.outline,p) for p in ring)
        occ=Occluders([t for t in assemble_full.scene_faces(scene) if t[2]!=mouth.name])
        pts=[mouth.frame.support().local_to_world(p) for p in ring]
        assert not any(occ.occluded(*p) for p in pts)
        tip=f.nose_mark()[3]
        assert all(not occ.occluded(*p) for p in tip)
        assert min(p[1] for p in tip)>max(p[1] for p in pts)
        _,nose,chin,r,yaw=f.facial_axis()
        a,b=pts[0],pts[len(pts)//2]
        centre=(a[0]+b[0])/2,f.HEIGHT-(a[1]+b[1])/2
        ratio=dist(centre,nose)/dist(chin,nose)
        assert dist(f.lerp2(nose,chin,ratio),centre)<1e-8 and 0<ratio<1
        length=dist(a,b)
        tilt=degrees(atan2(b[1]-a[1],a[0]-b[0]))
        print(turn,roll,nod,*[round(v,3) for v in (*centre,ratio,length,tilt)])
