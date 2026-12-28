"""Check the waist seam, projection and depth of both wings as the sitter moves."""
import math
from unittest.mock import patch
from itertools import product
import numpy as np
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from source.lines import Occluders,visible_runs_of_mark

def inspect():
    scene=f.build()
    sash=scene["parts"]["A-waist-wing"]
    a=sash.grid
    for row,nextrow in zip(a,a[1:]):
        for p,q,r,t in zip(row,row[1:],nextrow,nextrow[1:]):
            assert face_normal_z(p,q,t)<0 and face_normal_z(p,t,r)<0
    x,y=f.belt(.5,.5)
    assert math.dist((x,f.HEIGHT-y),a[8][20][:2])<1e-9
    faces=assemble_full.scene_faces(scene)
    other=[t for t in faces if t[2]!=sash.name]
    mesh=Occluders(other)
    assert all(mesh.occluded(*row[20]) for row in a)
    # Conservatively include triangles whose bounding boxes touch the sash.
    verts=np.array([v for v,_,_ in other])
    lo,hi=verts.min(axis=1),verts.max(axis=1)
    points=np.array(a).reshape(-1,3)
    overlap=((lo[:,:2]<=points.max(axis=0)[:2]) &
             (hi[:,:2]>=points.min(axis=0)[:2])).all(axis=1)
    margin=lo[overlap,2].min()-points[:,2].max()
    if margin<=0:
        # A yielding wing need only stay behind the arm where projections
        # overlap. Bound each pair separately before clipping close pairs.
        from scripts.vector_visibility import depth_plane,_clip_halfspace
        wing_faces=np.array([tri for tri,_,key in faces if key==sash.name])
        low,high=wing_faces.min(axis=1),wing_faces.max(axis=1)
        top=points[:,2].max()
        for i in np.flatnonzero(overlap & (lo[:,2]<=top)):
            hit=((low[:,:2]<=hi[i,:2]) & (high[:,:2]>=lo[i,:2])).all(axis=1)
            for j in np.flatnonzero(hit & (high[:,2]>=lo[i,2])):
                ring=list(other[i][0])
                wing=wing_faces[j].tolist()
                for k,p in enumerate(wing):
                    q,r=wing[k-2],wing[k-1]
                    def side(v):
                        return (q[0]-p[0])*(v[1]-p[1])-(q[1]-p[1])*(v[0]-p[0])
                    ring=_clip_halfspace(ring,side,side(r)>=0,0.)
                    if not ring: break
                if ring:
                    a0,b0,c0=depth_plane(wing)
                    gap=min(z-a0*x-b0*y-c0 for x,y,z in ring)
                    assert gap>1e-8,(mesh.names[i],gap)
        # Retain the signed global bound in the log, even when inconclusive.
    counts=[]
    for name,owner,_,line,_ in scene["sheet_marks"]:
        if owner==sash.name:
            runs=visible_runs_of_mark(line,mesh)
            assert runs
            counts.append(len(runs))
    for col in (0,-1):
        assert any(not mesh.occluded(*row[col]) for row in a)
    all_surfaces=Occluders(faces)
    paths={name:path for name,_,_,path,_ in scene["sheet_marks"]}
    assert paths["A-skirt-bias"][-1]==paths["A-skirt-bias-return"][0]
    for name in ("A-blouse-side-pull","A-skirt-bias","A-skirt-bias-return","A-skirt-crown"):
        path=paths[name]
        runs=visible_runs_of_mark(path,all_surfaces)
        assert runs,name
        for a,b in zip(path,path[1:]):
            assert math.dist(a[:2],b[:2])>0
        if name in scene["pressure"]:
            assert len(path)==len(scene["pressure"][name])
        counts.append(len(runs))
    return round(margin,5),counts

far,knee,(x,y)=f.LAYOUT["lap_supports"]
for turn,dx in product((26,31,36),(-8,0,8)):
    with patch.dict(f.LAYOUT,turn=turn,lap_supports=(far,knee,(x+dx,y))):
        print(turn,dx,inspect())
