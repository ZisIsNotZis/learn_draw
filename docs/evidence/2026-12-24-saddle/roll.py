"""Follow both sides of the seam across the raised knee."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from source.lines import Occluders,visible_runs_of_mark
from math import dist
from unittest.mock import patch
from itertools import product

far,knee,hip=f.LAYOUT["lap_supports"]
for dx,dy in product((-12,-6,0,6,12),(-8,0,8)):
    with patch.dict(f.LAYOUT,lap_supports=(far,(knee[0]+dx,knee[1]+dy),hip)):
        parts=f.lower_parts()
        band=parts["A-underskirt"]
        seam=parts["A-skirt-front"].grid[-1]
        assert max(dist(a,b) for a,b in zip(band.grid[0],seam,strict=True))<1e-8
        visible=Occluders([t for p in parts.values() for t in p.faces()])
        lip=band.grid[-1]
        runs=visible_runs_of_mark(lip,visible)
        top=max(lip[:len(lip)//2],key=lambda q:q[1])
        reverse=sum(face_normal_z(*t)<0 for t,_,_ in band.faces())
        print(dx,dy,reverse,len(runs),int(visible.occluded(*top)),round(top[0],1),round(f.HEIGHT-top[1],1))
