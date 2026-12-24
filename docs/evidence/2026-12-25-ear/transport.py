"""Track ear and rear hair material starting on the same nominal sight lines."""
from itertools import product
from unittest.mock import patch
import numpy as np
from source.full import figure as f, assemble_full
from scripts.vector_visibility import bbox, overlaps, depth_plane
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-16-hat'))
from crossings import intersect

EAR, HAIR = 'A-near-ear','A-hair-back'

def overlap_area(a,b):
    # Centre each projection at its edge to keep shared endpoints at zero.
    for tri in (a,b):
        for (x,y,_),(u,v,_) in zip(tri,tri[1:]+tri[:1]):
            def side(t):
                return [(i-x)*(v-y)-(j-y)*(u-x) for i,j,_ in t]
            p,q=side(a),side(b)
            if max(p)<=min(q) or max(q)<=min(p): return False
    return True

def query(faces, points, skip):
    box = bbox(points)
    top = np.full(len(points),-np.inf)
    owners = np.full(len(points),'field',dtype=object)
    ids = np.full(len(points),-1)
    weights = np.zeros((len(points),3))
    index = -1
    for t,_,key in faces:
        if key == HAIR:
            index += 1
        if key in skip or not overlaps(box,bbox(t)) or not depth_plane(t):
            continue
        a = np.array(t)
        uv = (points[:,:2]-a[2,:2]) @ np.linalg.inv(a[:2,:2]-a[2,:2])
        w = np.column_stack((uv,1-uv.sum(axis=1)))
        z = w @ a[:,2]
        hit = (w.min(axis=1)>=-1e-9) & (z>top)
        top[hit], owners[hit] = z[hit],key
        ids[hit],weights[hit] = index,w[hit]
    return owners,ids,weights

for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        faces=assemble_full.scene_faces(scene)
        ears=[t for t,_,k in faces if k==EAR]
        hair=np.array([t for t,_,k in faces if k==HAIR])
        tones=np.array([tone for _,tone,k in faces if k==HAIR])
        for tri in ears:
            z=tri[0][2]
            for t,_,key in faces:
                if key==EAR or not overlaps(bbox(t),bbox(tri)): continue
                if min(p[2] for p in t)<=z<=max(p[2] for p in t):
                    assert not (all(p[2]==z for p in t) and overlap_area(tri,t)),key
                    assert depth_plane(t) and not intersect(tri,t,depth_plane(t)),key
        # Preserve the authored outline order even when triangulation changes.
        rim=np.array([(q.u,q.v) for q in scene['parts'][EAR].component().outline])
        if (yaw,roll)==(32,-2):
            lookup={tuple(q):i for i,q in enumerate(rim)}
            # Equal spacing in the nominal projection avoids clustering on
            # long, thin triangles next to the cheek seam.
            step=.25 if "--dense" in sys.argv else .5
            axes=[np.arange(lo+step/2,hi,step) for lo,hi in zip(rim.min(0),rim.max(0))]
            points=np.stack(np.meshgrid(*axes),axis=-1).reshape(-1,2)
            groups=[]
            for t in ears:
                a=np.array(t)[:,:2]
                ix=[lookup[tuple(q)] for q in a]
                uv=(points-a[2]) @ np.linalg.inv(a[:2]-a[2])
                w=np.column_stack((uv,1-uv.sum(axis=1)))
                inside=w.min(axis=1)>0
                groups.extend((ix,row) for row in w[inside])
            indices=np.array([i for i,w in groups])
            bary=np.array([w for i,w in groups])
        cheek=np.column_stack((np.einsum('ij,ijk->ik',bary,rim[indices]),np.full(len(bary),.30)))
        visible=query(faces,cheek,set())[0]==EAR
        below,ids,weights=query(faces,cheek,{EAR})
        if (yaw,roll)==(32,-2):
            keep=visible & (below==HAIR)
            hi,hw=ids[keep],weights[keep]
            assert keep.any()
            print("rear fills",np.unique(tones[hi],return_counts=True),scene["parts"][HAIR].front_fill)
        rear=np.einsum('ij,ijk->ik',hw,hair[hi])
        current=query(faces,rear,{EAR})
        exposed=(current[0]==HAIR)&(current[1]==hi)
        delta=np.linalg.norm(rear[:,:2]-cheek[keep,:2],axis=1)
        if (yaw,roll)==(32,-2): assert max(delta)<1e-7
        print(yaw,roll,'ear',visible.sum(),'over hair',sum(visible & (below==HAIR)),
              'paired',visible[keep].sum(),exposed.sum(),'shift',np.round(np.median(delta),2),
              'hair off ear',sum(exposed & (query(faces,rear,set())[0]!=EAR)),flush=True)
