"""Measure the space between the two tips and identify what actually shows through."""
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.lines import Occluders
import numpy as np

def cut(part,y):
    def cuts():
        for tri,_,_ in part.faces():
            for (a,b,c),(d,e,g) in zip(tri,tri[1:]+tri[:1]):
                if min(b,e)<=y<max(b,e):
                    yield a+(d-a)*(y-b)/(e-b)
    hits=list(cuts())
    return min(hits),max(hits)

def cross(u,v):
    return u[:,0]*v[:,1]-u[:,1]*v[:,0]

def inspect(yaw):
    scene=f.build()
    occ=Occluders(assemble_full.scene_faces(scene))
    a,b,c=occ.a,occ.b,occ.c
    det=cross(a-c,b-c)
    valid=abs(det)>1e-10
    det=np.where(valid,det,1.)
    def support(x,y):
        pt=np.array((x,y,0))
        u,v=cross(pt-c,b-c)/det,cross(a-c,pt-c)/det
        z=c[:,2]+u*(a[:,2]-c[:,2])+v*(b[:,2]-c[:,2])
        hits=valid&(u>=0)&(v>=0)&(u+v<=1)
        return str(occ.names[np.argmax(np.where(hits,z,-np.inf))]) if hits.any() else 'field'
    p=scene['parts']
    for row in (505,535):
        y=f.HEIGHT-row-.5
        _,left=cut(p['A-hair-underlock-tip'],y)
        right,_=cut(p['A-hair-underlock'],y)
        assert left<right
        visible=[support(left+(right-left)*k/4,y) for k in (1,2,3)]
        assert visible == ["A-right-sleeve"] * 3, (yaw,row,visible)
        print(yaw,row,round(left,2),round(right,2),round(right-left,2),*visible)
for yaw in range(26,37):
    with patch.dict(f.LAYOUT,turn=yaw):
        inspect(yaw)
