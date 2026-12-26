"""Verify the coloured pieces tile each original triangle on the same depth plane."""
from itertools import product
from unittest.mock import patch
import numpy as np
from source.full import figure as f

def check(train):
    # Parent and child orders follow the fabric. Accumulate oriented area in
    # each parent frame, verifying containment and cancellation of interior edges.
    children=iter(train.faces())
    painted=0
    for tri,_,name in train.material_faces():
        remaining=1.
        edges=set()
        while remaining>1e-8:
            points,colour,key=next(children)
            assert name==key
            painted+=colour==f.BORDER_BLUE
            if points==tri:
                assert remaining==1.
                break
            a,b,c=np.array(tri)
            basis=np.stack([b-a,c-a],axis=1)
            uv=np.linalg.lstsq(basis,(np.array(points)-a).T,rcond=None)[0].T
            assert np.max(abs(a+uv@basis.T-points))<1e-8
            assert uv.min()>-1e-8 and uv.sum(axis=1).max()<1+1e-8
            area=np.linalg.det(uv[1:]-uv[0])
            assert area>0
            remaining-=area
            assert remaining>=-1e-8
            for p,q in zip(uv,np.roll(uv,-1,axis=0)):
                if any(abs(x)+abs(y)<1e-8 for x,y in zip((*p,1-sum(p)),(*q,1-sum(q)))):
                    continue
                e=tuple(map(tuple,np.round([p,q],8)))
                assert e not in edges
                if e[::-1] in edges: edges.remove(e[::-1])
                else: edges.add(e)
        assert not edges
    assert next(children,None) is None and painted>0
    return painted

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((-8,0,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        print(dx,dy,check(f.turned_band()),flush=True)
