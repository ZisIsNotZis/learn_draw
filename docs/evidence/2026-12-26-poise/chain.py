"""Test the actual shoulder, cuff, elbow and wrist in each assembled view."""
from math import dist,isclose
from itertools import product
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.parts.frames import face_normal_z
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import depth_plane,intersect

def inspect():
    scene=f.build()
    parts=scene['parts']
    sleeve=parts['A-right-sleeve'].frame.origin
    shoulder=sleeve.u,f.HEIGHT-sleeve.v
    arm=parts['A-arm'].grid
    def centre(row):
        x,y,z=row[2]
        return x,f.HEIGHT-y
    root,elbow,wrist=map(centre,(arm[0],arm[2],arm[-1]))
    assert arm[-1]==parts['A-hand'].grid[0]
    radius=f.chest()[1]
    assert isclose(dist(shoulder,elbow),2.15*radius)
    assert isclose(dist(elbow,wrist),1.77*radius)
    assert isclose(dist(shoulder,root)+dist(root,elbow),dist(shoulder,elbow))
    faces=assemble_full.scene_faces(scene)
    tri=np.array([t for t,_,_ in faces])
    lo,hi=tri.min(axis=1),tri.max(axis=1)
    hits=set()
    for t,_,owner in parts['A-arm'].faces():
        assert face_normal_z(*t)>0
        for j in np.flatnonzero(((hi>=np.min(t,axis=0))&(lo<=np.max(t,axis=0))).all(axis=1)):
            other,_,key=faces[j]
            if key==owner: continue
            if face_normal_z(*other)<0: other=other[::-1]
            plane=depth_plane(other)
            if plane and intersect(t,other,plane): hits.add(key)
    return hits,shoulder,elbow,wrist,f.head_ring()[0]

for weight in (-1,0,1):
    with patch.dict(f.LAYOUT,f.poise(weight)):
        far,knee,(x,y)=f.LAYOUT['lap_supports']
        for turn,dx,dy in product((26,31,36),(-8,0,8),(-8,0,8)):
            with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),
                            seat_depth=f.LAYOUT['seat_depth']-dx,turn=turn):
                hits,*points=inspect()
                print(weight,turn,dx,dy,hits,*[tuple(round(p,2) for p in q) for q in points],flush=True)
                assert not hits
