"""Check both leaves of the opened facing across the same knee sweep."""
from itertools import product
from math import dist
from pathlib import Path
import sys
from unittest.mock import patch
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane,intersect
from source.full import figure as f
from source.parts.frames import face_normal_z

far,knee,hip=f.LAYOUT["lap_supports"]
hips="--hip" in sys.argv
x,y=hip if hips else knee
for dx,dy in product((-8,0,8) if hips else (-12,-6,0,6,12),(-8,0,8)):
    moved=(x+dx,y+dy)
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,moved) if hips else (far,moved,hip),
                    seat_depth=f.LAYOUT['seat_depth']-(dx if hips else 0)):
        parts=f.lower_parts()
        band=parts.pop("A-underskirt")
        seam=parts["A-skirt-front"].grid[-1]
        assert max(dist(a,b) for a,b in zip(band.grid[0],seam,strict=True))<1e-8
        faces=band.faces()+[t for part in parts.values() for t in part.faces()]
        vertices=np.array([tri for tri,_,_ in faces])
        lo,hi=vertices.min(axis=1),vertices.max(axis=1)
        for i,(tri,_,_) in enumerate(band.faces()):
            col=(i//2)%64
            if not f.APRON_KNEE-1/64<col/64<f.APRON_LOOP:
                continue
            ids=np.flatnonzero(((hi>=lo[i])&(lo<=hi[i])).all(axis=1))
            for j in ids:
                if i==j:
                    continue
                other,_,name=faces[j]
                if face_normal_z(*other)<0:
                    other=other[::-1]
                plane=depth_plane(other)
                assert plane and not intersect(tri,other,plane),(dx,dy,i,j,name)
        print(dx,dy,"clear",flush=True)
