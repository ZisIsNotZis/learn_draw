"""Measure the folded train against itself and the rest of the draped skirt."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
from unittest.mock import patch
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-16-hat"))
from crossings import depth_plane, intersect
from source.parts.frames import face_normal_z
from source.full import figure as f
from source.lines import Occluders,visible_runs_of_mark

def measure(dx,dy):
    far,(x,y),hip=f.LAYOUT["lap_supports"]
    with patch.dict(f.LAYOUT,lap_supports=(far,(x+dx,y+dy),hip)):
        parts=f.build()["parts"]
        train=parts["A-skirt-teal"]
        # Grid indexing here follows the parent cells before any pigment splits.
        cloth=f.SheetPart.faces(train) if "--parents" in sys.argv else train.faces()
        neighbors=f.lower_parts().keys()-{train.name}
        faces=cloth+[face for key in sorted(neighbors) for face in parts[key].faces()]
        vertices=np.array([tri for tri,_,_ in faces])
        lo,hi=vertices.min(axis=1),vertices.max(axis=1)
        hits=Counter()
        folds=[]
        for i,(tri,_,_) in enumerate(cloth):
            row,col=divmod(i//2,f.TRAIN_COLS)
            if not (f.KNEE_ROOT<=row<f.KNEE_ROOT+f.FALL and -3<=col-f.KNEE_THREAD<=1):
                continue
            if face_normal_z(*tri)<0:
                folds.append(i)
            ids=np.flatnonzero(((hi>=lo[i]) & (lo<=hi[i])).all(axis=1))
            for j in ids:
                if i==j:
                    continue
                other,_,name=faces[j]
                if face_normal_z(*other)<0:
                    other=other[::-1]
                plane=depth_plane(other)
                if plane and intersect(tri,other,plane):
                    hits[name]+=1
        grid=train.grid
        lip=tuple(row[f.KNEE_THREAD-1] for row in grid[f.KNEE_ROOT:f.KNEE_ROOT+f.FALL+1])
        valley=next(points for name,_,_,points,_ in f.lap_marks(parts) if name=="A-skirt-valley-knee")
        runs=visible_runs_of_mark(valley,Occluders(cloth))
        print(dx,dy,len(folds),hits,runs,visible_runs_of_mark(lip,Occluders(faces)),flush=True)
        if "--negative" in sys.argv:
            assert hits=={"A-skirt-teal":8}
            return {},folds,runs
        # At each reverse triangle centre the same bolt must pass both
        # in front of the reverse and behind it, without coincident faces.
        mesh=Occluders(cloth)
        def cross(a,b):
            return a[:,0]*b[:,1]-a[:,1]*b[:,0]
        a,b,c=mesh.a,mesh.b,mesh.c
        det=cross(a-c,b-c)
        assert min(abs(det))>1e-8
        for index in folds:
            point=vertices[index].mean(axis=0)
            u,v=cross(point-c,b-c)/det,cross(a-c,point-c)/det
            z=c[:,2]+u*(a[:,2]-c[:,2])+v*(b[:,2]-c[:,2])
            layers=sorted(z[(u>0)&(v>0)&(u+v<1)])
            assert len(layers)==3 and abs(layers[1]-point[2])<1e-8
            assert min(np.diff(layers))>1e-5
        if "--control" in sys.argv:
            assert not folds and len(runs)==1
        else:
            assert folds and len(runs)==2
        return hits,folds,runs

for dx,dy in ([(0,0)] if "--quick" in sys.argv else product((-12,-6,0,6,12),(-8,0,8))):
    hits,folds,runs=measure(dx,dy)
    assert not hits
