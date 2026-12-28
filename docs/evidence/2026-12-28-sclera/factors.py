"""Signed nasal clearance, before line weight and colour, in projected units."""
from source.full import figure as f
from itertools import product
from unittest.mock import patch
import math

def cut(ring,y):
    cuts=[]
    for a,b in zip(ring,ring[1:]+ring[:1]):
        v,w=f.HEIGHT-a.v,f.HEIGHT-b.v
        if min(v,w)<=y<max(v,w):
            cuts.append(a.u+(b.u-a.u)*(y-v)/(w-v))
    return min(cuts) if cuts else None

def measure(eyes,y):
    white,blue=[cut(eyes['A-'+key+'-right'].outline,y) for key in ('eye','iris')]
    return None if white is None or blue is None else blue-white

for plane,cup in product((False,True),repeat=2):
    with patch.object(f,'PLANE',plane), patch.object(f,'CUP',cup):
        eyes=f.eye_parts()
        print(plane,cup,[round(measure(eyes,y+.5),2) for y in range(270,296,5)])
        # Horizontal intersections in the rolled head frame. A section
        # edge is affine until a vertex. Include all interior breakpoints.
        def horizontal(outline,roll):
            c,s=math.cos(roll),math.sin(roll)
            return tuple(f.Point(u=c*q.u-s*q.v,v=s*q.u+c*q.v) for q in outline)
        for welcome in (0.,.5,1.):
            widths=[]
            for yaw,roll,nod in product((29,32,35),(-2,1,4),(6,9,12)):
                with patch.dict(f.LAYOUT,f.attention(welcome)):
                    f.LAYOUT.update(head_turn=yaw,eye_roll=roll,nod=nod)
                    eyes=f.eye_parts()
                    def rim(key):
                        return horizontal(eyes['A-'+key+'-right'].outline,math.radians(roll))
                    pupil=rim('pupil')
                    cy=f.HEIGHT-sum(p.v for p in pupil)/len(pupil)
                    lo,hi=[cy+k*f.LAYOUT['head_radius'] for k in (.08,.20)]
                    white,blue=rim('eye'),rim('iris')
                    ys=[lo,hi]+[f.HEIGHT-p.v for p in white+blue if lo<f.HEIGHT-p.v<hi]
                    widths.append(min(cut(blue,y)-cut(white,y) for y in ys))
            if plane and cup:
                assert min(widths)>0,(welcome,min(widths))
            print(welcome,'range of minima',round(min(widths),2),round(max(widths),2),
                  'closed',sum(w<=0 for w in widths))
