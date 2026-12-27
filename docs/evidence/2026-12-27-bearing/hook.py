"""Inspect the depth of every projected finger overlap with the skirt."""
from itertools import product, combinations
from unittest.mock import patch
import sys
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
    for i,j in combinations(range(1,5),2):
        for tri,_,_ in parts[f'A-finger-{i}'].faces():
            for other,_,_ in parts[f'A-finger-{j}'].faces():
                if not overlaps(bbox(tri),bbox(other)): continue
                u,v,h=depth_plane(other)
                values=[z-u*x-v*y-h for x,y,z in common(tri,other)]
                if values and min(values)<-1e-8 and max(values)>1e-8:
                    raise AssertionError(('intersection',dx,dy,i,j,values))
    if "--strict" in sys.argv:
        rail=parts["A-skirt-teal"].grid
        assert rail[f.TRAIN_BEND+5][-1]==parts["A-finger-1"].grid[1][0]
        grip=next(path for name,_,_,path,_ in scene["sheet_marks"] if name=="A-skirt-valley-grip")
        assert grip[0]==rail[f.TRAIN_BEND+5][-1]
    cloth=set(f.lower_parts())
    faces=[(tri,name,bbox(tri),depth_plane(tri)) for tri,_,name in a.scene_faces(scene) if name in cloth]
    for i in range(1,5):
        digit=parts[f'A-finger-{i}']
        samples=[]
        for tri,_,_ in digit.faces():
            box=bbox(tri)
            for other,name,rect,plane in faces:
                if not plane or not overlaps(box,rect): continue
                u,v,h=plane
                for x,y,z in common(tri,other):
                    samples.append((z-u*x-v*y-h,name,x,f.HEIGHT-y))
        if samples:
            print(dx,dy,i,max(samples))
            if '--strict' in sys.argv:
                assert max(samples)[0]<1e-8
                if i==1: assert abs(max(samples)[0])<1e-8
        elif i==1:
            raise AssertionError('no hook')

far,knee,(x,y)=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        inspect()
