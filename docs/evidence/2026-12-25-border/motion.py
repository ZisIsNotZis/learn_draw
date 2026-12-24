"""Follow material points through the knee sweep without reselecting the closest colour."""
import numpy as np
from itertools import product
from unittest.mock import patch
from source.full import figure as f
from source.lines import Occluders

def sample(faces,source=None):
    m=Occluders(faces)
    a,b,c=m.a,m.b,m.c
    def cross(u,v):
        return u[:,0]*v[:,1]-u[:,1]*v[:,0]
    det=cross(a-c,b-c)
    valid=abs(det)>1e-10
    det=np.where(valid,det,1.)
    def nearest(pt):
        u,v=cross(pt-c,b-c)/det,cross(a-c,pt-c)/det
        z=c[:,2]+u*(a[:,2]-c[:,2])+v*(b[:,2]-c[:,2])
        i=np.argmax(np.where(valid&(u>=0)&(v>=0)&(u+v<=1),z,-np.inf))
        return i,np.array((u[i],v[i],1-u[i]-v[i]))
    if source is None:
        return [nearest(np.array((540.5,f.HEIGHT-y-.5,0))) for y in (880,908,936)]
    out=[]
    for i,weights in source:
        p=weights@np.array(faces[i][0])
        j,_=nearest(p)
        out.append((round(float(p[0]),1),round(float(f.HEIGHT-p[1]),1),i==j,faces[j][1]))
    return out

def garment():
    return [face for part in f.lower_parts().values() for face in part.faces()]

if __name__=="__main__":
    far,(x,y),hip=f.LAYOUT['lap_supports']
    base=garment()
    anchors=sample(base)
    print([(base[i][2],base[i][1]) for i,_ in anchors])
    for dx,dy in product((-12,-6,0,6,12),(-8,0,8)):
        with patch.dict(f.LAYOUT,lap_supports=(far,(x+dx,y+dy),hip)):
            moved=garment()
            assert len(moved)==len(base)
            result=sample(moved,anchors)
            assert all(hit for x1,y1,hit,c in result)
            assert [c for x1,y1,hit,c in result]==[f.BORDER_BLUE,f.MINT,f.BORDER_BLUE]
            assert result[0][1]<result[1][1]<result[2][1]
            print(dx,dy,result)
