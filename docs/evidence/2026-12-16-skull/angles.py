"""Local transfer probes. Count boundary failures rather than assume generality."""
from pathlib import Path
import sys
import math
from collections import Counter
from scripts.vector_visibility import visible_fragments
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import f,inside,inspect,crosses,edges
from itertools import combinations
from source.full import assemble_full
samples={}
for yaw in (29,32,35):
    for roll in (-2,1,4):
        with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
            scene = f.build()
            parts = scene["parts"]
            faces=assemble_full.scene_faces(scene)
            errors = inspect(parts)
            fringe = parts["A-hair-bangs"].outline
            for name,p in parts.items():
                if name.startswith(("A-eye-","A-lash-")):
                    if (any(inside(fringe,q) for q in p.outline) or
                            any(crosses(a,b) for a in edges(p.outline) for b in edges(fringe))):
                        errors[name+" vs fringe"] = True
                    assert not any(crosses(a,b) for a,b in combinations(edges(p.outline),2))
            assert not errors,errors
            def world(key):
                obj=parts[key]
                return set(obj.frame.support().local_to_world(q) for q in obj.outline)
            assert len(world("A-face") & world("A-neck"))>=3
            for key in ("A-face","A-neck","A-hair-bangs"):
                assert not any(crosses(a,b) for a,b in combinations(edges(parts[key].outline),2)),key
            bridge,nose,chin,_,_=f.facial_axis()
            eyes=math.dist(f.orbit(-1),f.orbit(1))
            roots=[]
            for side in ("left","right"):
                hair=parts["A-hair-lock-"+side]
                a,b=hair.grid[0]
                root=f.Point((a[0]+b[0])/2,(a[1]+b[1])/2)
                assert inside(fringe,root)
                roots.append((round(root.u,1),inside(fringe,root)))
            samples[yaw,roll]=(nose[0],chin[0],eyes,roots[0][0],roots[1][0])
            print(yaw,roll,round(nose[0],1),round(chin[0],1),round(eyes,1),roots)
            # Project each outer lock against the eye without changing the lid.
            def eye_areas(with_hair):
                group=[t for t in faces if t[2].startswith(("A-eye-","A-lash-","A-iris-","A-pupil-","A-glint-"))
                       or (with_hair and t[2].startswith("A-hair-lock-"))]
                areas=Counter()
                for ring,_,name in visible_fragments(group):
                    areas[name]+=abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1])))/2
                return areas
            plain,framed=eye_areas(False),eye_areas(True)
            print("lock overlap",{k:round(v-framed[k],1) for k,v in plain.items() if v-framed[k]>.01})
            assert all(framed[k]>0 for k in plain)
for roll in (-2,1,4):
    for a,b in ((29,32),(32,35)):
        nose,chin,width,left,right=samples[a,roll]
        N,C,W,L,R=samples[b,roll]
        assert nose-N>chin-C>0 and width>W
        assert L>left and R<right
