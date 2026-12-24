"""Check the swept opening against the current eye construction and control."""
from scripts.vector_visibility import depth_plane
from collections import Counter
from scripts.articulated_construction import Point
import numpy as np
import math
from importlib.util import module_from_spec,spec_from_file_location
from itertools import combinations,product
from pathlib import Path
import sys
from unittest.mock import patch
from source.full import figure as f,assemble_full
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'2026-12-16-gaze'))
from containment import crosses,edges,inside
spec=spec_from_file_location('source.full.control',sys.argv[1])
old=module_from_spec(spec)
sys.modules[spec.name]=old
spec.loader.exec_module(old)
for yaw,roll in product((32,29,35),(-2,1,4)):
    params=dict(head_turn=yaw,eye_roll=roll)
    with patch.dict(f.LAYOUT,**params),patch.dict(old.LAYOUT,**params):
        rings=[]
        for model in (old,f):
            layout=model.LAYOUT
            ring,temple=model.fringe(layout['bangs_anchors'],depth=layout['bang_depth'])
            assert not any(crosses(a,b) for a,b in combinations(edges(ring),2))
            rings.append(ring)
        changed=[i for i,(a,b) in enumerate(zip(*rings,strict=True)) if a!=b]
        assert changed==list(range(100,127))
        assert rings[0][changed[0]-1]==rings[1][changed[0]-1]
        print(yaw,roll,changed[0],changed[-1],flush=True)
        scene=f.build()
        parts=scene['parts']
        assert parts['A-hair-bangs'].outline==rings[1]
        for key in ('A-eye-right','A-lash-right','A-eye-left','A-lash-left'):
            status=[[inside(r,p) for p in parts[key].outline] for r in rings]
            if key.startswith("A-eye-"):
                assert status[0]==status[1]
            print(key,*map(sum,status))
        # Shoot through both banks on a one-unit lattice. Only count centres
        # whose membership changed. Include foreground layers such as the brim.
        sample=rings[0][changed[0]-1:changed[-1]+2]+rings[1][changed[0]-1:changed[-1]+2]
        coords=[(u+.5,v+.5) for u in range(math.floor(min(p.u for p in sample)),math.ceil(max(p.u for p in sample)))
                            for v in range(math.floor(min(p.v for p in sample)),math.ceil(max(p.v for p in sample)))]
        holes=[q for q in coords if inside(rings[0],Point(*q))!=inside(rings[1],Point(*q))]
        assert holes and all(inside(rings[0],Point(*q)) for q in holes)
        xs,ys=np.array(holes).T
        bounds=(xs.min(),xs.max(),ys.min(),ys.max())
        top=np.full(len(xs),-np.inf)
        owner=np.full(len(xs),'field',dtype=object)
        for tri,_,name in assemble_full.scene_faces(scene):
            xx,yy,_=zip(*tri)
            if max(xx)<bounds[0] or min(xx)>bounds[1] or max(yy)<bounds[2] or min(yy)>bounds[3]:
                continue
            plane=depth_plane(tri)
            if not plane: continue
            a,b,c=plane
            sides=[(x2-x1)*(ys-y1)-(y2-y1)*(xs-x1) for (x1,y1,_),(x2,y2,_) in zip(tri,tri[1:]+tri[:1])]
            z=a*xs+b*ys+c
            hit=((np.min(sides,axis=0)>=0)|(np.max(sides,axis=0)<=0))&(z>top)
            top[hit],owner[hit]=z[hit],name
        print("opened",yaw,roll,Counter(owner[top<.396]),"still covered",Counter(owner[top>=.396]),flush=True)
