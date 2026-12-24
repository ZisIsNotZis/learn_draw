"""Record the whole projected geometry and the part of the outside arm stroke that survives."""
from source.full import figure as f,assemble_full
from source.lines import Occluders,densify,visible_runs_of_mark
from hashlib import sha256
import math

def xy(p):
    return tuple(round(k,2) for k in (p[0],f.HEIGHT-p[1]))

s=f.build()
key='A-hair-underlock'
world=assemble_full.scene_faces(s)
projected=[(tuple(p[:2] for p in tri) if name==key else tri,tone,name) for tri,tone,name in world]
print('all except strand depth',sha256(repr(projected).encode()).hexdigest())
strand=s['parts'][key].grid
a,b=strand[len(strand)//2]
print('midpoint',xy(tuple((u+v)/2 for u,v in zip(a,b))),round(math.dist(a,b),2))
occ=Occluders(world)
end=None
for name in ('A-arm-side-1','A-hand-side-1','A-finger-4-side-1'):
    pts=next(p for k,_,_,_,p in assemble_full.mark_geometry(s) if k==name)
    knots=densify(pts)
    runs=visible_runs_of_mark(pts,occ)
    assert runs and (end is None or end==knots[runs[0][0]])
    end=knots[runs[-1][-1]]
    print(name,[(xy(knots[i]),xy(knots[j])) for i,j in runs])
for name in (key+'-outer',key+'-inner'):
    pts=next(p for k,_,_,_,p in assemble_full.mark_geometry(s) if k==name)
    knots=densify(pts)
    print(name,[(xy(knots[i]),xy(knots[j])) for i,j in visible_runs_of_mark(pts,occ)])
