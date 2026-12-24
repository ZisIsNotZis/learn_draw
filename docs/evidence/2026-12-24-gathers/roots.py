"""Measure the support gap between each fold and the apron under its projected vertices."""
import numpy as np
from source.full import figure as f
from source.parts.frames import SheetPart
from source.lines import Occluders, visible_runs_of_mark, densify
from source.full import assemble_full

parts=f.lower_parts()
apron=parts['A-skirt-front']
# Include the cells reassigned to the tucked cloth.
mesh=Occluders(SheetPart.faces(apron))
a,b,c=mesh.a,mesh.b,mesh.c
def cross(p,q):
    return p[:,0]*q[:,1]-p[:,1]*q[:,0]
det=cross(a-c,b-c)
assert np.all(det>0)
for key in ('A-fold-mint','A-fold-shadow'):
    strip=parts[key]
    offsets=[]
    for row in strip.grid:
        for p in row:
            u,v=cross(p-c,b-c)/det,cross(a-c,p-c)/det
            hit=(u>=-1e-8)&(v>=-1e-8)&(u+v<=1+1e-8)
            assert hit.any(),p
            z=c[:,2]+(a[:,2]-c[:,2])*u+(b[:,2]-c[:,2])*v
            offsets.append(p[2]-z[hit].max())
    print(key,len(offsets),min(offsets),max(offsets))
    if hasattr(f,'TUCKS'):
        assert max(map(abs,offsets))<1e-10

# Trace the two sides of the gathers to their first visible station.
scene=f.build()
occluders=Occluders(assemble_full.scene_faces(scene))
for name in ('A-fold-mint','A-fold-shadow'):
    grid=parts[name].grid
    for col in (0,-1):
        rail=tuple(row[col] for row in grid)
        points=densify(rail)
        runs=visible_runs_of_mark(rail,occluders)
        def screen(i):
            x,y,_=points[i]
            return round(x,1),round(f.HEIGHT-y,1)
        print(name,col,'start',screen(0),'visible',[(screen(a),screen(b)) for a,b in runs])
        assert len(runs)==1 and runs[0][0]>0
if hasattr(f,'TUCKS'):
    from collections import Counter
    whole = Counter(tri for tri,_,_ in SheetPart.faces(apron))
    pieces = Counter(tri for part in (apron,parts['A-fold-mint'],parts['A-fold-shadow'])
                     for tri,_,_ in part.faces())
    assert whole==pieces and max(whole.values())==1
    print(len(whole),'triangles covered once')
