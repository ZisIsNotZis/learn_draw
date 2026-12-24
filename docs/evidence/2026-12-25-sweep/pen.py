"""Compare drawn centreline samples with depth at the same surface stations."""
from itertools import product
from unittest.mock import patch
from collections import Counter
from source.full import figure as f,assemble_full
from source import lines
from scripts.vector_visibility import bbox,overlaps,depth_plane
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import intersect

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        faces=assemble_full.scene_faces(scene)
        def focus(k):
            return k.startswith('A-hair-brow-') or k=='A-hair-bangs'
        # The moved sheets are planar. Test all neighbours that span each plane.
        planes={k:t[0][2] for t,_,k in faces if focus(k)}
        for name,z in planes.items():
            others=[(t,k) for t,_,k in faces if min(p[2] for p in t)<z<max(p[2] for p in t)]
            for t,_,k in faces:
                if k!=name: continue
                for u,label in others:
                    if overlaps(bbox(t),bbox(u)) and depth_plane(u):
                        assert not intersect(t,u,depth_plane(u)),(yaw,roll,k,label)
        leaks=Counter()
        drawn=Counter()
        for name,key,_,_,points in assemble_full.mark_geometry(scene):
            if not focus(key): continue
            x,y,u,v=bbox(points)
            local=[face for face in faces if overlaps((x-1,y-1,u+1,v+1),bbox(face[0])) and
                   max(p[2] for p in face[0])>=planes[key]-1e-6]
            occluders=lines.Occluders(local)
            samples=lines.densify(points)
            runs=lines.visible_runs(samples,occluders)
            with patch.object(lines,'DEPTH_TOLERANCE',1e-5):
                for a,b in runs:
                    drawn[key]+=b-a+1
                    leaks[key]+=sum(occluders.occluded(*p) for p in samples[a:b+1])
        print(yaw,roll,dict(+leaks),drawn['A-hair-brow-sweep'],flush=True)
        if hasattr(f,"BROW_STEP"): assert not +leaks and drawn["A-hair-brow-sweep"]
