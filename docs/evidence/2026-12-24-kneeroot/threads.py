"""Measure supported mark runs and separate depth loss from screen light."""
from collections import defaultdict
from hashlib import sha256
import json
from math import dist
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.lines import Occluders, densify, visible_runs_of_mark
from source.parts.frames import face_normal_z

def digest(value):
    return sha256(repr(value).encode()).hexdigest()

def screen(point):
    return [round(point[0],2),round(f.HEIGHT-point[1],2)]

def color(hexcode):
    return bytes.fromhex(hexcode[1:])

def illuminate(x,y,light):
    rim=light['rim']
    winding=sum((1 if b<d else -1) for (a,b),(c,d) in zip(rim,rim[1:]+rim[:1])
                if min(b,d)<=y<max(b,d) and x<a+(c-a)*(y-b)/(d-b))
    if not winding:
        return
    (a,b),(c,d)=light['axis']
    t=max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2)))
    stops=light['stops']
    for (l,lo),(r,hi) in zip(stops,stops[1:]):
        if l<=t<=r:
            return [1-(s+(q-s)*(t-l)/(r-l))/255 for s,q in zip(color(lo),color(hi))]

scene=f.build()
parts=scene['parts']
train='A-skirt-teal'
faces=assemble_full.scene_faces(scene)
oc=Occluders(faces)
runs={}
for name,owner,style,points,ink in scene['sheet_marks']:
    if owner!=train:
        continue
    dense=densify(points)
    intervals=visible_runs_of_mark(points,oc)
    delta=[p-q for p,q in zip(color(ink),color(parts[train].front_fill))]
    buckets=defaultdict(float)
    for first,last in intervals:
        for a,b in zip(dense[first:last],dense[first+1:last+1]):
            x,y=[(u+v)/2 for u,v in zip(a,b)][:2]
            if not (0<=x<f.WIDTH and 0<=y<f.HEIGHT):
                continue
            length=dist(a[:2],b[:2])
            shade=delta
            for light in scene['lights']:
                gain=illuminate(x,f.HEIGHT-y,light)
                if gain:
                    buckets[light['name']]+=length
                    shade=[u*v for u,v in zip(shade,gain)]
            buckets['visible']+=length
            buckets['contrast integral']+=length*dist(shade,(0,0,0))
    runs[name]=dict(start=screen(points[0]),end=screen(points[-1]),
                    intervals=[[screen(dense[i]),screen(dense[j])] for i,j in intervals],
                    bare=round(dist(delta,(0,0,0)),1),
                    lit=round(buckets.pop('contrast integral')/buckets['visible'],1),
                    lengths={k:round(v,1) for k,v in buckets.items()})
far,near,hip=f.LAYOUT['lap_supports']
sweep=[]
for dx in range(-12,13):
    knee=near[0]+dx,near[1]
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,hip)):
        pieces=f.lower_parts()
        cloth=pieces[train]
        det=min(face_normal_z(*t) for t,_,_ in cloth.faces()[len(cloth.grid)//2*2*f.TRAIN_COLS:])
        assert det>0
        marks={n:pts for n,k,_,pts,_ in f.lap_marks(pieces) if k==train}
        root=marks['A-skirt-valley-knee'][0]
        assert root==marks['A-skirt-ridge'][-1]
        if hasattr(f,'KNEE_ROOT'):
            assert abs(root[0]-knee[0])<1e-8
        sweep.append((knee[0],screen(root),round(det,2)))
print(json.dumps(dict(runs=runs,sweep=sweep,
    fixed=digest([(k,p) for k,p in parts.items() if k!=train]),
    lights=digest(scene['lights']),grid=digest(parts[train].grid),
    marks={n:digest((k,c,pts,ink)) for n,k,c,pts,ink in scene['sheet_marks']})))
