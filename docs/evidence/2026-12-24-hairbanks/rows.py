"""Measure the outer bank, both edges of the opening and the front lock."""
from source.full import figure as f, assemble_full
from source.lines import Occluders, densify, visible_runs_of_mark
from source.parts.frames import face_normal_z
from hashlib import sha256
from math import dist
from collections import Counter
import numpy as np

scene = f.build()
rear = "A-hair-fall-right"
parts = scene["parts"]
world = assemble_full.scene_faces(scene)
occ = Occluders(world)
print("other triangles",sha256(repr([t for t in world if not t[2].startswith(rear)]).encode()).hexdigest())
def xy(p):
    return round(p[0]),round(f.HEIGHT-p[1])

def visible_at(point):
    x,y = point[:2]
    a,b,c = occ.a,occ.b,occ.c
    def cross(p,q):
        return (p[:,0]-x)*(q[:,1]-y)-(p[:,1]-y)*(q[:,0]-x)
    u,v,w = cross(b,c),cross(c,a),cross(a,b)
    total = u+v+w
    ok = (abs(total)>1e-10)&(((u>=0)&(v>=0)&(w>=0))|((u<=0)&(v<=0)&(w<=0)))
    if not ok.any():
        return "field"
    z = (u*a[:,2]+v*b[:,2]+w*c[:,2])[ok]/total[ok]
    return occ.names[ok][np.argmax(z)]

body = parts[rear].grid
rim = parts.get(rear+"-rim")
outer = rim.grid if rim else body
front = parts["A-hair-underlock"].grid
assert front[0] == parts[rear+"-shade"].grid[len(body)//4]
print("outer",[(i,xy(outer[i][0])) for i in range(6,21,2)])
for key in parts:
    if key.startswith(rear):
        print(key,Counter(int(np.sign(face_normal_z(*t))) for t,_,_ in parts[key].faces()))
if rim:
    for i,((_,a),(b,_)) in enumerate(zip(outer,body,strict=True)):
        if a!=b:
            mid = [(p+q)/2 for p,q in zip(a,b)]
            print(i,xy(mid),round(dist(a,b),2),visible_at(mid))
for name,k,_,line,_ in scene["sheet_marks"]:
    if k.startswith(rear):
        p = densify(line)
        print(name,[(xy(p[i]),xy(p[j])) for i,j in visible_runs_of_mark(line,occ)])

# Distinguish a sleeve exposed inside the fork from a clear view of
# the field. Only inspect the interval bounded by the two new edges.
if rim:
    from itertools import groupby
    for y in (465,505,525,535,545,555,565,575,585):
        def at_height(bank,col):
            for row,next_row in zip(bank,bank[1:]):
                x0,y0,_ = row[col]
                x1,y1,_ = next_row[col]
                if y0>=f.HEIGHT-y>y1:
                    return x0+(x1-x0)*(f.HEIGHT-y-y0)/(y1-y0)
        left,right = at_height(body,0),at_height(outer,1)
        for key,xs in groupby(range(int(left)+1,int(right)+1),
                              lambda x:visible_at((x,f.HEIGHT-y))):
            points=list(xs)
            print(y,key,points[0],points[-1])
