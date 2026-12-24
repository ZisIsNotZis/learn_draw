"""Relative pupil height through the opening in the rolled head frame, before ink."""
from source.full import figure as f
from itertools import product
from unittest.mock import patch
from math import cos,sin,radians
for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        c,s=cos(radians(roll)),sin(radians(roll))
        eyes=f.eye_parts()
        for side in ('left','right'):
            def ring(k):
                return [(p.u*c-p.v*s,-p.u*s-p.v*c) for p in eyes[f'A-{k}-{side}'].outline]
            pupil=ring('pupil')
            x,y=[sum(vals)/len(vals) for vals in zip(*pupil)]
            def span(k):
                pts=ring(k)
                cuts=[b+(x-a)*(v-b)/(u-a) for (a,b),(u,v) in zip(pts,pts[1:]+pts[:1])
                      if min(a,u)<=x<max(a,u)]
                assert len(cuts)==2
                return sorted(cuts)
            top=span('lash')[1]
            bottom=span('eye')[1]
            assert top<span('pupil')[0]<y<span('pupil')[1]<bottom
            print(yaw,roll,side,round(bottom-top,2),round((y-top)/(bottom-top),3))
