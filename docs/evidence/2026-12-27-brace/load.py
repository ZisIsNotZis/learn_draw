"""Audit signed clearance over the whole common projection, including the wrist weft."""
from itertools import product
from unittest.mock import patch
import math
from source.full import figure as f, assemble_full as a
from scripts.vector_visibility import bbox,overlaps,depth_plane,_clip_halfspace

def common(tri,cloth):
    polygon=list(tri)
    for i,p in enumerate(cloth):
        q,r=cloth[i-2],cloth[i-1]
        def side(v):
            return (q[0]-p[0])*(v[1]-p[1])-(q[1]-p[1])*(v[0]-p[0])
        polygon=_clip_halfspace(polygon,side,side(r)>=0,0.)
        if not polygon: break
    return polygon

def inspect():
    scene=f.build()
    parts=scene["parts"]
    cloth=set(f.lower_parts())
    faces=[(tri,name,bbox(tri),depth_plane(tri)) for tri,_,name in a.scene_faces(scene) if name in cloth]
    wrist=parts['A-hand'].grid[0]
    assert wrist==parts['A-arm'].grid[-1]
    inner,edge=parts["A-skirt-teal"].grid[f.TRAIN_BEND+1][-2:]
    t=math.dist(wrist[0],edge)/math.dist(inner,edge)
    assert wrist[1]==edge and 0<t<1
    assert math.dist(wrist[0],tuple(a+t*(b-a) for a,b in zip(edge,inner)))<1e-9
    result=[]
    for key in ('A-arm','A-hand','A-thumb'):
        samples=[]
        for tri,_,_ in parts[key].faces():
            box=bbox(tri)
            for other,name,rect,plane in faces:
                if not plane or not overlaps(box,rect): continue
                u,v,h=plane
                for x,y,z in common(tri,other):
                    samples.append((z-u*x-v*y-h,name,x,f.HEIGHT-y))
        low=min(samples)
        assert abs(low[0])<1e-8,(turn,dx,dy,key,low)
        result.append(low[0])
    print(turn,dx,dy,math.dist(*wrist[:2]),*(round(x,8) for x in result),flush=True)

far,knee,(x,y)=f.LAYOUT['lap_supports']
for turn,dx,dy in product((31,26,36),(0,-8,8),(0,-8,8)):
    with patch.dict(f.LAYOUT,turn=turn,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        inspect()
