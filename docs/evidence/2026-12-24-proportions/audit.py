"""Check for transverse crossings amongst moving upper figure components."""
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from unittest.mock import patch
from pathlib import Path
from collections import Counter
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import depth_plane,intersect

for yaw in ([31] if '--quick' in sys.argv else range(26,37)):
    with patch.dict(f.LAYOUT,turn=yaw):
        scene=f.build()
        faces=[(t,n,depth_plane(t)) for t,_,n in assemble_full.scene_faces(scene)
               if min(f.HEIGHT-p[1] for p in t)<750 and max(f.HEIGHT-p[1] for p in t)>280]
        xyz=np.asarray([t for t,n,p in faces])
        lo,hi=xyz.min(axis=1),xyz.max(axis=1)
        hits=Counter()
        for i,(t,n,plane) in enumerate(faces):
            if plane is None:
                continue
            possible=np.flatnonzero((lo[:i,2]<=hi[i,2])&(hi[:i,2]>=lo[i,2])&
                                    (lo[:i,0]<=hi[i,0])&(hi[:i,0]>=lo[i,0])&
                                    (lo[:i,1]<=hi[i,1])&(hi[:i,1]>=lo[i,1]))
            for j in possible:
                u,k,q=faces[j]
                if k!=n and q and intersect(t,u,q):
                    hits[tuple(sorted((n,k)))]+=1
        lock=scene['parts']['A-hair-underlock']
        signs=Counter(np.sign(face_normal_z(*t)) for t,_,_ in lock.faces())
        print(yaw,signs,hits,flush=True)
        assert not hits and set(signs)=={-1},(yaw,hits,signs)
