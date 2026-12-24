"""Test an earlier release on the upper side of the far turn."""
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane,intersect
from source.full import figure as f

far,(x,y),hip=f.LAYOUT["lap_supports"]
for dx,dy in product((-12,-6,0,6,12),(-8,0,8)):
    with patch.dict(f.LAYOUT,lap_supports=(far,(x+dx,y+dy),hip)):
        parts=f.lower_parts()
        cream=parts.pop("A-fold-cream")
        upper=cream.faces()[:f.far_row()*2*(len(cream.grid[0])-1)]
        faces=cream.faces()+[t for part in parts.values() for t in part.faces()]
        vertices=np.array([tri for tri,_,_ in faces])
        lo,hi=vertices.min(axis=1),vertices.max(axis=1)
        for i,(tri,_,_) in enumerate(upper):
            ids=np.flatnonzero(((hi>=lo[i])&(lo<=hi[i])).all(axis=1))
            for j in ids:
                if i==j:
                    continue
                other,_,name=faces[j]
                plane=depth_plane(other)
                assert plane and not intersect(tri,other,plane),(dx,dy,i,j,name)
        print(dx,dy,"clear",flush=True)
        if dx==dy==0:
            print([(round(row[-1][0]),round(f.HEIGHT-row[-1][1])) for row in cream.grid[f.TRAIN_BEND:f.far_row()+1]])
