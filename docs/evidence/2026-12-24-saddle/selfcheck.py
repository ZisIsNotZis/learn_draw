"""Check for transverse self-intersections within the doubled lining."""
import sys
from pathlib import Path
import numpy as np
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import intersect,depth_plane
from source.full import figure as f

p=f.lower_parts()
triangles=[(tri,key,depth_plane(tri)) for key in ("A-underskirt",)
           for tri,_,_ in p[key].faces()]
vertices=np.array([tri for tri,_,_ in triangles])
lo,hi=vertices.min(axis=1),vertices.max(axis=1)
pairs=Counter()
for i,(tri,_,_) in enumerate(p["A-underskirt"].faces()):
    candidates=np.flatnonzero(((hi>=np.min(tri,axis=0))&(lo<=np.max(tri,axis=0))).all(axis=1))
    for j in candidates[candidates<i]:
        other,key,plane=triangles[j]
        if plane and intersect(tri,other,plane):
            pairs[key]+=1
print(dict(pairs))
