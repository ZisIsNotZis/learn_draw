"""Detect a finite shared area even when neither triangle passes through the other."""
from source.full import figure as f,assemble_full
from scripts.vector_visibility import bbox,overlaps,depth_plane,_clip_halfspace
from collections import Counter
from unittest.mock import patch
import sys

def common(a,b):
    poly=list(a)
    for j in range(3):
        p,q,r=b[j],b[(j+1)%3],b[(j+2)%3]
        def side(v):
            return (q[0]-p[0])*(v[1]-p[1])-(q[1]-p[1])*(v[0]-p[0])
        poly=_clip_halfspace(poly,side,side(r)>=0,0)
        if not poly:
            return []
    return poly

def coincident(scene):
    key='A-hair-underlock'
    triangles=[(t,n,bbox(t),depth_plane(t)) for t,_,n in assemble_full.scene_faces(scene) if n!=key]
    areas=Counter()
    for tri,_,_ in scene['parts'][key].faces():
        box=bbox(tri)
        for other,name,rect,plane in triangles:
            if not plane or not overlaps(box,rect):
                continue
            a,b,c=plane
            p=common(tri,other)
            if p and max(abs(z-a*x-b*y-c) for x,y,z in p)<1e-8:
                areas[name]+=abs(sum(x*v-u*y for (x,y,_),(u,v,_) in zip(p,p[1:]+p[:1])))/2
    return areas

for yaw in range(26,37):
    with patch.dict(f.LAYOUT,turn=yaw):
        areas=coincident(f.build())
        print(yaw,areas)
        if '--negative' in sys.argv:
            assert areas['A-hair-fall-right-shade']>0
        else:
            assert sum(areas.values())<1e-6
