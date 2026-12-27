"""Measure the shared iris/lash chord and canthal tilt in the projected head."""
import math
from unittest.mock import patch
from source.full import figure as f

def inspect(side,parts):
    def ring(key):
        return parts['A-'+key+'-'+side].outline
    def arc(rim):
        return list(zip(rim,rim[1:]))
    def hit(a,b,c,d):
        u,v=b.u-a.u,b.v-a.v
        x,y=d.u-c.u,d.v-c.v
        z=u*y-v*x
        if abs(z)<1e-10: return
        t=((c.u-a.u)*y-(c.v-a.v)*x)/z
        s=((c.u-a.u)*v-(c.v-a.v)*u)/z
        if 0<=t<1 and 0<=s<1: return a.u+t*u,f.HEIGHT-a.v-t*v
    lid=ring('lash')[:25]
    iris=ring('iris')
    pts=[q for a,b in arc(lid) for c,d in arc(iris+iris[:1]) if (q:=hit(a,b,c,d))]
    nose,temple=lid[0],lid[-1]
    tilt=math.degrees(math.atan2(nose.v-temple.v,abs(nose.u-temple.u)))
    print(side,round(tilt,1),[(round(x,1),round(y,1)) for x,y in pts])
    return len(pts)

for step in range(9):
    with patch.dict(f.LAYOUT,f.attention(step/8)):
        p=f.eye_parts()
        for side in ('left','right'):
            n=inspect(side,p)
            assert n==2,(step,side,n)
