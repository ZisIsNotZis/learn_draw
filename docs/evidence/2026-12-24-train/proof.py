"""Distinguish a shared material point from a junction the camera can see."""
from unittest.mock import patch
from collections import Counter
from hashlib import sha256
from math import dist
import numpy as np
from source.full import figure as f,assemble_full
from source.lines import Occluders,visible_runs_of_mark,densify
from source.parts.frames import SheetPart

def screen(p):
    return round(p[0],2),round(f.HEIGHT-p[1],2)

def inspect(parts,faces):
    train=parts['A-skirt-teal']
    # Geometry and winding must be unchanged even when the banks carry light.
    tris=train.faces()
    assert [t for t,_,_ in tris]==[t for t,_,_ in SheetPart.faces(train)]
    counts=Counter(c for _,c,_ in tris)
    mesh=Occluders(tris)
    a,b,c=mesh.a,mesh.b,mesh.c
    def cross(p,q):
        return p[:,0]*q[:,1]-p[:,1]*q[:,0]
    det=cross(a-c,b-c)
    assert min(det)>0
    def hit(p):
        u,v=cross(p-c,b-c)/det,cross(a-c,p-c)/det
        z=c[:,2]+u*(a[:,2]-c[:,2])+v*(b[:,2]-c[:,2])
        return (u>=-1e-8)&(v>=-1e-8)&(u+v<=1+1e-8)&(abs(p[2]-z)<1e-8)
    occ=Occluders(faces)
    marks={k:pts for k,owner,_,pts,_ in f.lap_marks(parts) if owner==train.name}
    for path in marks.values():
        for p,q in zip(path,path[1:]):
            assert (hit(p)&hit(q)).any()
    valley,lip=[marks['A-skirt-'+side+'-hip'] for side in ('valley','lip')]
    assert valley[0]==lip[0]
    x,y,z=valley[0]
    assert not (hit((x,y,z+.001))&hit(valley[1])).any()
    starts=[]
    for path in (valley,lip):
        runs=visible_runs_of_mark(path,occ)
        assert len(runs)==1
        starts.append(screen(densify(path)[runs[0][0]]))
    return screen(valley[0]),starts,round(dist(*starts),2),counts

scene=f.build()
faces=assemble_full.scene_faces(scene)
print('geometry',sha256(repr([(t,k) for t,_,k in faces]).encode()).hexdigest())
print('full',inspect(scene['parts'],faces))
base=f.LAYOUT['lap_supports']
for index in range(3):
    for dx,dy in ((-8,0),(8,0),(0,-8),(0,8)):
        supports=list(base)
        x,y=supports[index]
        supports[index]=(x+dx,y+dy)
        with patch.dict(f.LAYOUT,lap_supports=supports):
            parts=f.lower_parts()
            local=[face for part in parts.values() for face in part.faces()]
            print(index,dx,dy,*inspect(parts,local)[:3])
