"""Does the upper lash meet the iris above the pupil, before adding ink?"""
from source.full import figure as f
from unittest.mock import patch
from itertools import product
import math

def span(loop,x):
    values=[f.HEIGHT-a.v-(b.v-a.v)*(x-a.u)/(b.u-a.u)
            for a,b in zip(loop,loop[1:]+loop[:1])
            if min(a.u,b.u)<=x<max(a.u,b.u)]
    assert len(values)==2
    return min(values),max(values)

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        p=f.eye_parts()
        for side in ('left','right'):
            def loop(name):
                return p['A-'+name+'-'+side].outline
            def upright(points):
                # Counter-rotate into the frame of the orbital axis.
                c,s=math.cos(math.radians(roll)),math.sin(math.radians(roll))
                return tuple(f.Point(a.u*c-a.v*s,a.u*s+a.v*c) for a in points)
            def probe(transform):
                pupil,lash,iris=map(transform,map(loop,('pupil','lash','iris')))
                xs=[v.u for v in pupil]
                overlap=[]
                for i in range(17):
                    x=min(xs)+(max(xs)-min(xs))*i/16
                    upper,lower=span(lash,x)
                    start,end=span(iris,x)
                    overlap.append(min(lower,end)-max(upper,start))
                return [round(v,2) for v in (min(overlap),overlap[8],max(overlap))]
            print(yaw,roll,side,*probe(lambda p:p),*probe(upright))
